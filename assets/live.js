/* 신불당아트센터 공용 작은 스크립트 (12/12)
   1) 날짜 따라 '지금 전시'를 바꿈: data-ex-show(보이기 시작) ~ data-ex-end(끝) 사이에만 보이고,
      data-ex-start(개막) 전이면 [data-ex-state]에 data-soon 글자, 개막 뒤면 data-now 글자.
      같은 data-ex-group 안에서 보이는 것이 없으면 data-ex-fallback="그룹"이 보임. 날짜는 한국 시간.
   2) 전화(tel:)·카카오톡·네이버 톡톡·네이버 예약 누름을 네이버 애널리틱스 이벤트로 남김(1/2 바꿈):
      wcs.event('Center', tel|kakao|talk|naverbooking) → 애널리틱스 > 이벤트 메뉴에서 셈.
      (예전 ?nt_tap= 주소 꼬리표 방식은 애널리틱스가 꼬리표를 지워 0건이었음, 드림 사이트는 12/21에 먼저 바꿈) */
(function () {
  var today = new Date(Date.now() + 9 * 3600e3).toISOString().slice(0, 10);
  var shown = {};
  var items = document.querySelectorAll('[data-ex-show]');
  for (var i = 0; i < items.length; i++) {
    var el = items[i], show = el.getAttribute('data-ex-show'), end = el.getAttribute('data-ex-end');
    var start = el.getAttribute('data-ex-start') || show, g = el.getAttribute('data-ex-group') || '';
    var on = today >= show && today <= end;
    el.hidden = !on;
    if (on) {
      shown[g] = true;
      var st = el.querySelectorAll('[data-ex-state]');
      for (var j = 0; j < st.length; j++) st[j].textContent = st[j].getAttribute(today < start ? 'data-soon' : 'data-now');
    }
  }
  var fb = document.querySelectorAll('[data-ex-fallback]');
  for (var k = 0; k < fb.length; k++) fb[k].hidden = !!shown[fb[k].getAttribute('data-ex-fallback')];

  function kind(a) {
    var t = a.getAttribute('data-track'); if (t) return t;
    var h = a.getAttribute('href') || '';
    if (h.indexOf('tel:') === 0) return 'tel';
    if (h.indexOf('pf.kakao.com') > -1) return 'kakao';
    if (h.indexOf('talk.naver.com') > -1) return 'talk';
    if (h.indexOf('booking.naver.com') > -1) return 'naverbooking';
    return '';
  }
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var k = kind(a);
    if (!k) return;
    try { if (window.wcs && typeof wcs.event === 'function') wcs.event('Center', k); } catch (err) {}
  }, true);
})();
