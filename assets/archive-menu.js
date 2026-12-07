(function () {
  'use strict';
  var sheet = document.getElementById('amSheet');
  var backdrop = document.getElementById('amBackdrop');
  var trigger = document.getElementById('amTrigger');
  var closeBtn = document.getElementById('amClose');
  if (!sheet || !backdrop || !trigger) return;

  var lastFocus = null;
  var hideTimer = null;
  var isOpen = false;

  function items() {
    return Array.prototype.slice.call(sheet.querySelectorAll('a[href], button:not([disabled])'));
  }

  function open() {
    if (hideTimer) { window.clearTimeout(hideTimer); hideTimer = null; }
    lastFocus = document.activeElement;
    isOpen = true;
    sheet.hidden = false;
    backdrop.hidden = false;
    document.body.classList.add('am-open');
    trigger.setAttribute('aria-expanded', 'true');
    window.requestAnimationFrame(function () {
      window.requestAnimationFrame(function () {
        if (!isOpen) return;
        sheet.classList.add('is-open');
        backdrop.classList.add('is-open');
      });
    });
    if (closeBtn) closeBtn.focus();
  }

  function close() {
    if (!isOpen) return;
    isOpen = false;
    sheet.classList.remove('is-open');
    backdrop.classList.remove('is-open');
    document.body.classList.remove('am-open');
    trigger.setAttribute('aria-expanded', 'false');
    hideTimer = window.setTimeout(function () {
      sheet.hidden = true;
      backdrop.hidden = true;
      hideTimer = null;
    }, 240);
    if (lastFocus && lastFocus.focus) lastFocus.focus();
    else trigger.focus();
  }

  trigger.addEventListener('click', function () {
    if (isOpen) close(); else open();
  });
  if (closeBtn) closeBtn.addEventListener('click', close);
  backdrop.addEventListener('click', close);

  document.addEventListener('keydown', function (event) {
    if (!isOpen) return;
    if (event.key === 'Escape') { event.preventDefault(); close(); return; }
    if (event.key !== 'Tab') return;
    var list = items();
    if (!list.length) return;
    var first = list[0];
    var last = list[list.length - 1];
    if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
    else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
  });

  // 메뉴에서 다른 페이지로 이동할 때 스크롤 잠금 표시가 남지 않게 한다.
  window.addEventListener('pagehide', function () {
    document.body.classList.remove('am-open');
  });
})();
