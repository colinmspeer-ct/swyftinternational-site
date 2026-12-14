// Swyft International: tiny progressive enhancement for lead forms. The site works without JS.
// Same mechanism as swyft-hq.com: the form opens the visitor's email app addressed to colin@swyft-hq.com.
(function () {
  var labels = { name: 'Name', company: 'Company', email: 'Email', phone: 'Phone', role: 'Role needed', page: 'Page' };
  var wanted = new URLSearchParams(location.search).get('role');
  document.querySelectorAll('form.lead-form').forEach(function (form) {
    var sel = form.querySelector('select[name="role"]');
    if (wanted && sel) Array.prototype.forEach.call(sel.options, function (o) { if (o.text === wanted) sel.value = o.value || o.text; });
    var page = form.querySelector('input[name="page"]');
    if (page) page.value = location.href;
    var status = form.querySelector('.form-status');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var trap = form.querySelector('input[name="_gotcha"]');
      if (trap && trap.value) return;
      var data = new FormData(form);
      var lines = [];
      data.forEach(function (v, k) { if (k !== '_gotcha') lines.push((labels[k] || k) + ': ' + v); });
      var subject = 'Swyft International search' + (data.get('role') ? ': ' + data.get('role') : '') + (data.get('company') ? ' (' + data.get('company') + ')' : '');
      var to = form.getAttribute('data-email');
      location.href = 'mailto:' + to + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
      if (status) status.textContent = 'Opening your email app… If nothing happens, email ' + to + ' or call 267-606-8667.';
    });
  });
})();
