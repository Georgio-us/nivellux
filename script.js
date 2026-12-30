'use strict';

const LEADS_API_URL = document.querySelector('#estimate-form')?.action.split('/form/')[0];

function collectLeadFields(form) {
    const fields = Array.from(form.querySelectorAll('input, select, textarea'));
    const values = {};

    fields.forEach((field, idx) => {
        if (field.disabled || field.hasAttribute('data-nl-match')) return;
        const type = (field.type || '').toLowerCase();
        if (type === 'submit' || type === 'button' || type === 'hidden') return;

        const key = field.name || field.id || field.getAttribute('placeholder') || `field_${idx + 1}`;
        let value = '';

        if (type === 'radio') {
            if (!field.checked) return;
            value = field.value || 'selected';
        } else if (type === 'checkbox') {
            if (!field.checked) return;
            value = field.value || 'checked';
        } else {
            value = (field.value || '').trim();
            if (!value) return;
        }

        if (values[key] === undefined) {
            values[key] = value;
        } else if (Array.isArray(values[key])) {
            values[key].push(value);
        } else {
            values[key] = [values[key], value];
        }
    });

    if (form.hasAttribute('data-inline-estimate')) values.works = 'turnkey';
    return values;
}

const submissionKeys = new WeakMap();
async function sendLeadToBackend(form, source) {
    if (!LEADS_API_URL) throw new Error('LEADS_API_URL is not configured');
    const fields = collectLeadFields(form);
    const signature = JSON.stringify(fields);
    if (submissionKeys.get(form)?.signature !== signature) {
        submissionKeys.set(form, { signature, id: window.crypto?.randomUUID?.() });
    }
    const payload = {
        submissionId: submissionKeys.get(form).id,
        measurement: window.nlMeasurement?.(),
        source,
        pageUrl: window.nlLeadUrl?.() || location.origin + location.pathname,
        language: document.documentElement.lang || 'ru',
        submittedAt: new Date().toISOString(),
        fields
    };

    const res = await fetch(LEADS_API_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
    });

    if (!res.ok) {
        throw new Error(`Lead API responded with ${res.status}`);
    }
    const result = await res.json();
    if (result.ok !== true || !result.id) throw new Error('Lead was not confirmed');
    submissionKeys.delete(form);
    return result.id;
}

const uiLanguage = document.documentElement.lang;
const ui = {
    ru: { close: 'Закрыть', edit: 'Параметры ремонта', error: 'Не удалось отправить заявку. Повторите попытку или позвоните нам.', sending: 'Отправляем…' },
    es: { close: 'Cerrar', edit: 'Datos de la reforma', error: 'No se pudo enviar la solicitud. Inténtelo de nuevo o llámenos.', sending: 'Enviando…' },
    uk: { close: 'Закрити', edit: 'Параметри ремонту', error: 'Не вдалося надіслати заявку. Спробуйте ще раз або зателефонуйте нам.', sending: 'Надсилаємо…' },
    en: { close: 'Close', edit: 'Renovation details', error: 'We couldn’t send your request. Please try again or call us.', sending: 'Sending…' }
}[uiLanguage] || {};

async function submitLead(form, source, onSuccess) {
    const button = form.querySelector('button[type="submit"]');
    if (button.disabled) return;
    let error = form.querySelector('.v4-form-error');
    if (!error) {
        error = document.createElement('p');
        error.className = 'v4-form-error';
        error.setAttribute('role', 'alert');
        button.before(error);
    }
    error.textContent = '';
    const label = button.textContent;
    button.disabled = true;
    button.textContent = ui.sending;
    try {
        let prepare;
        try { prepare = window.nlPrepareMatch?.(form); } catch { /* Optional measurement. */ }
        const id = await sendLeadToBackend(form, source);
        let hash;
        if (prepare && id) {
            try { hash = await prepare(); } catch { /* Preserve ordinary conversion tracking. */ }
        }
        try {
            const event = { lead_form: source, transaction_id: String(id) };
            if (hash) event.nl_ec = { sha256_phone_number: hash };
            window.nlMeasure?.('generate_lead', event);
        } catch (error) {
            console.warn('Measurement unavailable', error);
        }
        onSuccess();
    } catch (err) {
        console.error('[Lead] Submission failed', err);
        error.textContent = ui.error;
    } finally {
        button.disabled = false;
        button.textContent = label;
    }
}

document.querySelectorAll('form[data-inline-estimate]').forEach(form => {
    form.addEventListener('submit', event => {
        event.preventDefault();
        submitLead(form, 'estimate-form', () => {
            form.hidden = true;
            const result = document.getElementById('estimate-success');
            result.hidden = false;
            result.focus();
        });
    });
});

try { window.nlEnableMatching?.(); } catch { /* Measurement is optional. */ }

function initEstimate(estimateModal) {
    const site = document.querySelector('.v4-site');
    const panel = estimateModal.querySelector('.overflow-y-auto');
    const close = panel.querySelector('[data-close-estimate]');
    close.classList.add('v4-dialog-close');
    close.setAttribute('aria-label', ui.close);
    panel.tabIndex = -1;
    let opener;

    function display(show) {
        estimateModal.inert = !show;
        estimateModal.classList.toggle('opacity-0', !show);
        estimateModal.classList.toggle('pointer-events-none', !show);
        document.body.classList.toggle('v4-dialog-open', show);
        if (site) site.inert = show;
        if (show) {
            panel.scrollTop = 0;
            panel.focus({preventScroll: true});
        } else {
            opener?.focus({preventScroll: true});
        }
    }

    estimateModal.querySelectorAll('[data-close-estimate]').forEach(item => {
        item.addEventListener('click', () => display(false));
    });
    document.addEventListener('keydown', event => {
        if (event.key === 'Escape' && !estimateModal.inert) display(false);
    });

    const estimateForm = document.getElementById('estimate-form');
    const estimateOptions = document.createElement('details');
    const estimateSummary = document.createElement('summary');
    if (estimateForm) {
        estimateOptions.className = 'v4-estimate-options';
        estimateOptions.open = true;
        estimateSummary.textContent = ui.edit;
        estimateOptions.append(estimateSummary);
        const groups = Array.from(estimateForm.children).slice(0, 3);
        groups[0].before(estimateOptions);
        estimateOptions.append(...groups);
    }

    // Keep the native selects as form values and provide a styled disclosure for picking options.
    const quickQuote = document.getElementById('v4-quick-quote');
    const pickers = [];
    quickQuote?.querySelectorAll('select').forEach(select => {
        const field = select.closest('.v4-quote-field');
        const wrapper = document.createElement('div');
        wrapper.className = field.className;
        field.replaceWith(wrapper);
        wrapper.append(...field.children);
        const picker = document.createElement('details');
        const summary = document.createElement('summary');
        const menu = document.createElement('div');
        menu.className = 'v4-picker-menu';
        const label = select.getAttribute('aria-label');
        summary.setAttribute('aria-label', label + ': ' + select.selectedOptions[0].text);
        summary.textContent = select.selectedOptions[0].text;
        for (const option of select.options) {
            const button = document.createElement('button');
            button.type = 'button';
            button.textContent = option.text;
            button.setAttribute('aria-pressed', String(option.selected));
            button.addEventListener('click', () => {
                select.value = option.value;
                summary.textContent = option.text;
                summary.setAttribute('aria-label', label + ': ' + option.text);
                menu.querySelector('[aria-pressed="true"]')?.setAttribute('aria-pressed', 'false');
                button.setAttribute('aria-pressed', 'true');
                picker.open = false;
                summary.focus();
            });
            menu.append(button);
        }
        picker.append(summary, menu);
        wrapper.append(picker);
        select.hidden = true;
        pickers.push(picker);
        summary.addEventListener('click', () => pickers.forEach(other => {
            if (other !== picker) other.open = false;
        }));
        picker.addEventListener('keydown', event => {
            if (event.key === 'Escape' && picker.open) {
                picker.open = false;
                summary.focus();
                event.stopPropagation();
            }
        });
    });
    document.addEventListener('click', event => pickers.forEach(picker => {
        if (!picker.contains(event.target)) picker.open = false;
    }));

    const estimatePicker = document.getElementById('estimate-picker');
    const estimateContacts = document.getElementById('estimate-form-container');
    const estimateTitle = estimateContacts?.querySelector('h3');
    if (estimateTitle) estimateTitle.id ||= 'estimate-contact-title';
    const showEstimatePicker = show => {
        if (!estimatePicker) return;
        estimatePicker.hidden = !show;
        estimateContacts.classList.toggle('hidden', show);
        estimateModal.setAttribute('aria-labelledby', show ? 'quick-quote-title' : estimateTitle.id);
    };


    estimateForm.addEventListener('submit', event => {
        event.preventDefault();
        submitLead(estimateForm, 'estimate-form', () => {
            estimateContacts.classList.add('hidden');
            const success = document.getElementById('estimate-success');
            success.classList.remove('hidden');
            success.classList.add('flex');
            success.tabIndex = -1;
            success.focus();
        });
    });

    function openCalculator() {
        opener = document.activeElement;
        setMobileMenuOpen(false);
        const success = document.getElementById('estimate-success');
        success.classList.add('hidden');
        success.classList.remove('flex');
        estimateForm.reset();
        estimateForm.querySelector('.v4-form-error')?.remove();
        showEstimatePicker(true);
        pickers.forEach(picker => { picker.open = false; });
        display(true);
    }

    quickQuote?.addEventListener('submit', event => {
        event.preventDefault();
        const quick = event.currentTarget;
        showEstimatePicker(false);
        const estimate = document.getElementById('estimate-form');
        const selectValue = (name) => quick.elements.namedItem(name)?.value;
        const checkValue = (name, value) => {
            const field = Array.from(estimate.querySelectorAll(`[name="${name}"]`)).find(input => input.value === value);
            if (field) field.checked = true;
        };
        checkValue('object_type', selectValue('quick_object'));
        checkValue('object_area', selectValue('quick_area'));
        checkValue('works', selectValue('quick_work'));
        estimateSummary.textContent = Array.from(quick.querySelectorAll('select'), select => select.selectedOptions[0].text).join(' · ');
        estimateOptions.open = false;
        estimateModal.querySelector('.overflow-y-auto').scrollTop = 0;
        estimateModal.querySelector('.overflow-y-auto').focus({ preventScroll: true });
    });

    estimateModal.setAttribute('role', 'dialog');
    estimateModal.setAttribute('aria-modal', 'true');
    estimateModal.inert = true;
    estimateModal.classList.add('ready');
    document.querySelectorAll('a[href="#estimate"]').forEach(link => {
        link.addEventListener('click', event => {
            if (event.ctrlKey || event.metaKey || event.shiftKey) return;
            event.preventDefault();
            openCalculator();
        });
    });
    const fromHash = () => {
        if (location.hash === '#estimate') openCalculator();
    };
    window.addEventListener('hashchange', fromHash);
    fromHash();
}

const mobileMenuBtn = document.getElementById('mobile-menu-btn');
const mobileMenuPanel = document.getElementById('mobile-menu-panel');
const iconOpen = document.getElementById('mobile-menu-icon-open-wrap');
const iconClose = document.getElementById('mobile-menu-icon-close-wrap');
const headerLanguagePicker = document.querySelector('.v4-header-right .nl-language-picker');

function setMobileMenuOpen(open) {
    if (!mobileMenuBtn || !mobileMenuPanel) return;
    mobileMenuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (open && headerLanguagePicker) headerLanguagePicker.open = false;
    const menuLabels = { ru: ['Открыть меню', 'Закрыть меню'], es: ['Abrir menú', 'Cerrar menú'], uk: ['Відкрити меню', 'Закрити меню'], en: ['Open navigation', 'Close navigation'] };
    const labels = menuLabels[document.documentElement.lang] || menuLabels.ru;
    mobileMenuBtn.setAttribute('aria-label', labels[open ? 1 : 0]);
    mobileMenuPanel.classList.toggle('hidden', !open);
    if (iconOpen && iconClose) {
        iconOpen.classList.toggle('hidden', open);
        iconClose.classList.toggle('hidden', !open);
    }
}

headerLanguagePicker?.addEventListener('toggle', () => {
    if (headerLanguagePicker.open) setMobileMenuOpen(false);
});

if (mobileMenuBtn && mobileMenuPanel) {
    mobileMenuBtn.addEventListener('click', () => {
        const open = mobileMenuBtn.getAttribute('aria-expanded') === 'true';
        setMobileMenuOpen(!open);
    });

    document.querySelectorAll('.mobile-nav-link').forEach((link) => {
        link.addEventListener('click', () => setMobileMenuOpen(false));
    });

    window.addEventListener('resize', () => {
        if (window.innerWidth >= 768) setMobileMenuOpen(false);
    });
}

document.querySelectorAll('.faq-item').forEach(item => {
    item.querySelector('button').addEventListener('click', () => {
        const expand = !item.classList.contains('active');
        document.querySelectorAll('.faq-item').forEach(other => {
            const active = other === item && expand;
            other.classList.toggle('active', active);
            other.querySelector('button').setAttribute('aria-expanded', String(active));
        });
    });
});

function setupCarousel(track, mobileOnly = false) {
    if (!track) return;
    const slides = Array.from(track.children);
    const controls = document.createElement('div');
    controls.className = 'v4-carousel-dots' + (mobileOnly ? ' v4-carousel-mobile' : '');
    const itemLabel = {
        ru: mobileOnly ? 'Проект' : 'Фото',
        es: mobileOnly ? 'Proyecto' : 'Foto',
        uk: mobileOnly ? 'Проєкт' : 'Фото',
        en: mobileOnly ? 'Project' : 'Photo'
    }[uiLanguage];
    const snapPosition = slide => Math.min(slide.offsetLeft, track.scrollWidth - track.clientWidth);
    const dots = slides.map((slide, index) => {
        const dot = document.createElement('button');
        dot.type = 'button';
        dot.setAttribute('aria-label', itemLabel + ' ' + (index + 1) + ' / ' + slides.length);
        dot.addEventListener('click', () => track.scrollTo({
            left: snapPosition(slide),
            behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'
        }));
        controls.append(dot);
        return dot;
    });
    track.after(controls);
    const update = () => {
        const index = slides.reduce((best, slide, i) =>
            Math.abs(snapPosition(slide) - track.scrollLeft) < Math.abs(snapPosition(slides[best]) - track.scrollLeft) ? i : best, 0);
        dots.forEach((dot, i) => {
            if (index === i) dot.setAttribute('aria-current', 'true');
            else dot.removeAttribute('aria-current');
        });
    };
    track.addEventListener('scroll', update, { passive: true });
    if (mobileOnly) window.addEventListener('resize', update);
    update();
}
setupCarousel(document.querySelector('.v4-project-grid'), true);

const modal = document.getElementById('estimate-modal');
if (modal) initEstimate(modal);
