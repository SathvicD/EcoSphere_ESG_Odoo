(function () {
  const API_BASE = (window.ECOS_API_BASE || '').replace(/\/+$/, '');

  function setErrors(formEl, errors) {
    // Clear all field errors
    formEl.querySelectorAll('[data-err-for]').forEach((el) => {
      el.textContent = '';
    });

    if (!errors) return;

    for (const key of Object.keys(errors)) {
      const errEl = formEl.querySelector(`[data-err-for="${CSS.escape(key)}"]`);
      if (errEl) errEl.textContent = errors[key];

      const input = formEl.querySelector(`[name="${key}"]`);
      if (input) input.classList.add('is-invalid');
    }

    // Remove invalid class for fields without errors
    formEl.querySelectorAll('input').forEach((input) => {
      const name = input.getAttribute('name');
      if (!errors[name]) input.classList.remove('is-invalid');
    });
  }

  function wireSignin() {
    const form = document.getElementById('signinForm');
    if (!form) return;

    const globalError = document.getElementById('signinGlobalError');
    const globalSuccess = document.getElementById('signinGlobalSuccess');
    const submitBtn = document.getElementById('signinSubmit');

    form.addEventListener('submit', async (e) => {
      e.preventDefault();

      globalError.classList.add('d-none');
      globalSuccess.classList.add('d-none');
      globalError.textContent = '';
      globalSuccess.textContent = '';

      setErrors(form, null);

      if (!form.checkValidity()) {
        form.classList.add('was-validated');
        return;
      }

      const email = form.elements.email.value.trim();
      const password = form.elements.password.value;

      submitBtn.disabled = true;
      submitBtn.innerHTML = 'Signing in <span class="spinner-border spinner-border-sm ms-2" role="status" aria-hidden="true"></span>';

      try {
        const res = await fetch(`${API_BASE}/signin`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          credentials: 'include',
          body: JSON.stringify({ email, password }),
        });

        const data = await res.json().catch(() => ({}));

        if (!res.ok) {
          if (data && data.errors) {
            setErrors(form, data.errors);
          }
          globalError.textContent = data.message || 'Invalid credentials.';
          globalError.classList.remove('d-none');
          return;
        }

        globalSuccess.textContent = data.message || 'Signed in successfully.';
        globalSuccess.classList.remove('d-none');

        // Redirect after short delay so user sees success.
        setTimeout(() => {
          window.location.href = 'dashboard.html';
        }, 400);
      } catch (err) {
        globalError.textContent = 'Signin failed. Please try again.';
        globalError.classList.remove('d-none');
      } finally {
        submitBtn.disabled = false;
        submitBtn.innerHTML = 'Login <i class="bi bi-arrow-right-short ms-1"></i>';
      }
    });
  }

  function wireSignup() {
    const form = document.getElementById('signupForm');
    if (!form) return;

    const globalError = document.getElementById('signupGlobalError');
    const globalSuccess = document.getElementById('signupGlobalSuccess');
    const submitBtn = document.getElementById('signupSubmit');

    form.addEventListener('submit', async (e) => {
      e.preventDefault();

      globalError.classList.add('d-none');
      globalSuccess.classList.add('d-none');
      globalError.textContent = '';
      globalSuccess.textContent = '';

      setErrors(form, null);

      if (!form.checkValidity()) {
        form.classList.add('was-validated');
        return;
      }

      const payload = {
        name: form.elements.name.value,
        email: form.elements.email.value,
        phone: form.elements.phone.value,
        password: form.elements.password.value,
        confirmPassword: form.elements.confirmPassword.value,
      };

      submitBtn.disabled = true;
      submitBtn.innerHTML = 'Creating account <span class="spinner-border spinner-border-sm ms-2" role="status" aria-hidden="true"></span>';

      try {
        const res = await fetch(`${API_BASE}/signup`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          credentials: 'include',
          body: JSON.stringify(payload),
        });

        const data = await res.json().catch(() => ({}));

        if (!res.ok) {
          if (data && data.errors) {
            setErrors(form, data.errors);
            globalError.textContent = data.message || 'Please fix the errors and try again.';
          } else {
            globalError.textContent = data.message || 'Signup failed. Please try again.';
          }
          globalError.classList.remove('d-none');
          return;
        }

        globalSuccess.textContent = data.message || 'Account created successfully.';
        globalSuccess.classList.remove('d-none');

        setTimeout(() => {
          window.location.href = 'signin.html';
        }, 650);
      } catch (err) {
        globalError.textContent = 'Signup failed. Please try again.';
        globalError.classList.remove('d-none');
      } finally {
        submitBtn.disabled = false;
        submitBtn.innerHTML = 'Create account <i class="bi bi-arrow-right-short ms-1"></i>';
      }
    });
  }

  function wireDashboardUser() {
    // Optional: populate user name on existing static pages
    const nameEls = document.querySelectorAll('[data-user-name]');
    if (!nameEls.length) return;

    // If API isn't available (e.g. opening file://), silently skip.
    fetch(`${API_BASE}/me`, { method: 'GET', credentials: 'include' })
      .then((r) => (r.ok ? r.json() : Promise.reject(r)))
      .then((data) => {
        if (!data || !data.ok) return;
        nameEls.forEach((el) => {
          el.textContent = data.name || '';
        });
      })
      .catch(() => {
        // Not authenticated -> redirect to signin
        const cur = window.location.pathname.split('/').pop() || '';
        if (cur && cur !== 'signin.html') {
          window.location.href = 'signin.html';
        }
      });
  }

  function wireLogout() {
    document.addEventListener('click', async (e) => {
      const target = e.target.closest('[data-logout]');
      if (!target) return;

      e.preventDefault();
      try {
        await fetch(`${API_BASE}/logout`, { method: 'POST', credentials: 'include' });
      } catch (_) {
        // ignore
      }
      window.location.href = 'signin.html';
    });
  }

  // Basic reveal support (same as dashboard style)
  const revealEls = document.querySelectorAll('.reveal');
  if (revealEls.length) {
    const obs = new IntersectionObserver(
      (entries) => {
        for (const ent of entries) {
          if (ent.isIntersecting) {
            ent.target.classList.add('in');
            obs.unobserve(ent.target);
          }
        }
      },
      { threshold: 0.15 }
    );
    revealEls.forEach((el) => obs.observe(el));
  }

  wireSignin();
  wireSignup();
  wireDashboardUser();
  wireLogout();
})();


