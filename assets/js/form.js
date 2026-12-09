function initChipGroup(groupId, inputName) {
  const input = document.querySelector(`input[name="${inputName}"]`);
  const btns  = Array.from(document.querySelectorAll(`#${groupId} button`));
  btns.forEach(btn => {
    btn.addEventListener('click', () => {
      const wasActive = btn.classList.contains('is-active');
      btns.forEach(b => { b.classList.remove('is-active'); b.setAttribute('aria-pressed', 'false'); });
      if (!wasActive) { btn.classList.add('is-active'); btn.setAttribute('aria-pressed', 'true'); }
      if (input) input.value = wasActive ? '' : btn.textContent.trim();
    });
  });
}

export function initDeviceToggle() { initChipGroup('device-buttons', 'device'); }
export function initIssueToggle()  { initChipGroup('issue-buttons', 'issue_type'); }

// Bookings are sent to the shop on WhatsApp (no backend needed).
const BOOKING_WHATSAPP = '233200039371';

export function initBookingForm() {
  const form        = document.getElementById('wireless-book-form');
  const submitBtn   = document.getElementById('submit-btn');
  const deviceInput = document.querySelector('input[name="device"]');
  const issueInput  = document.querySelector('input[name="issue_type"]');
  const deviceBtns  = Array.from(document.querySelectorAll('#device-buttons button'));
  const issueBtns   = Array.from(document.querySelectorAll('#issue-buttons button'));

  if (!form || !submitBtn) return;

  const defaultLabel = submitBtn.innerHTML;

  // Inline error message under the button
  const errBox = document.createElement('p');
  errBox.setAttribute('role', 'alert');
  errBox.style.cssText = 'display:none;margin-top:0.75rem;font-size:0.85rem;font-weight:500;color:oklch(var(--primary-600));text-align:center;';
  submitBtn.insertAdjacentElement('afterend', errBox);

  const showError = (msg, el) => {
    errBox.textContent = msg;
    errBox.style.display = 'block';
    if (el) { el.scrollIntoView({ behavior: 'smooth', block: 'center' }); if (el.focus) el.focus({ preventScroll: true }); }
  };

  form.addEventListener('submit', e => {
    e.preventDefault();
    errBox.style.display = 'none';

    const val  = name => (form.elements[name] ? form.elements[name].value.trim() : '');
    const name  = val('customer_name');
    const phone = val('customer_phone');
    const email = val('customer_email');
    const date  = val('preferred_date');
    const notes = val('message');

    if (!deviceInput || !deviceInput.value) return showError('Please select your device.', document.getElementById('device-buttons'));
    if (!issueInput || !issueInput.value)   return showError('Please select the issue type.', document.getElementById('issue-buttons'));
    if (!name)  return showError('Please enter your full name.', form.elements.customer_name);
    if (phone.replace(/\D/g, '').length < 9) return showError('Please enter a valid phone number.', form.elements.customer_phone);
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return showError('Please enter a valid email address.', form.elements.customer_email);

    const lines = [
      'Hi Wireless, I would like to book a repair.',
      '',
      `Device: ${deviceInput.value}`,
      `Issue: ${issueInput.value}`,
      `Name: ${name}`,
      `Phone: ${phone}`,
      `Email: ${email}`,
    ];
    if (date)  lines.push(`Preferred date: ${new Date(date + 'T00:00').toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short', year: 'numeric' })}`);
    if (notes) lines.push('', `Details: ${notes}`);

    const url = `https://wa.me/${BOOKING_WHATSAPP}?text=${encodeURIComponent(lines.join('\n'))}`;
    const win = window.open(url, '_blank', 'noopener');
    if (!win) window.location.href = url;

    submitBtn.disabled  = true;
    submitBtn.innerHTML = '<i class="ph ph-check"></i> Opening WhatsApp…';

    form.reset();
    [...deviceBtns, ...issueBtns].forEach(b => { b.classList.remove('is-active'); b.setAttribute('aria-pressed', 'false'); });
    if (deviceInput) deviceInput.value = '';
    if (issueInput)  issueInput.value  = '';

    setTimeout(() => {
      submitBtn.disabled  = false;
      submitBtn.innerHTML = defaultLabel;
    }, 4000);
  });
}
