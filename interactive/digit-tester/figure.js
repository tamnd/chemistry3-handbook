/* F4, chapter 12: a slip in a CAS number and the check digit. The hand goes round a wheel of ten marks by the sum. */
chbFigure("digit-tester", (function () {
  var W = 510, H = 236;
  var BOTTLES = [["caffeine", "58082"], ["aspirin", "50782"], ["vanillin", "121335"], ["salicylic acid", "69727"]];

  function typed(v) {
    var d = BOTTLES[v.bottle - 1][1].split("").map(Number), from = d.slice(), i = v.swap - 1, q;
    if (v.place > 0 && v.place <= d.length) d[v.place - 1] = v.digit;
    if (i >= 0 && i + 1 < d.length) { q = d[i]; d[i] = d[i + 1]; d[i + 1] = q; }
    return { d: d, moved: d.map(function (x, k) { return x !== from[k]; }) };
  }
  function run(v) {
    var t = typed(v), n = t.d.length, rows = [], sum = 0, k;
    for (k = 1; k < n; k++) { sum += k * t.d[n - 1 - k]; rows.push([k, t.d[n - 1 - k], k * t.d[n - 1 - k], sum]); }
    return { rows: rows, sum: sum, check: t.d[n - 1], d: t.d, moved: t.moved };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = run(v), pass = r.sum % 10 === r.check;
      return { sum: r.sum, last: r.sum % 10, check: r.check, say: !pass ? "found" : r.moved.some(Boolean) ? "missed" : "right" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", r = run(v), n = r.d.length, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      var x = 24, cx = 392, cy = 106, R = 68;
      function at(k, q) { var a = 2 * Math.PI * k / 10; return [cx + q * Math.sin(a), cy - q * Math.cos(a)]; }
      out += '<text class="lab" x="24" y="22">' + BOTTLES[v.bottle - 1][0] + (vi ? ", số được gõ" : ", as typed") + "</text>";
      r.d.forEach(function (d, i) {
        if (r.moved[i]) out += '<rect class="fill-soft" x="' + (x - 3) + '" y="32" width="20" height="28" rx="4"/>';
        out += '<text style="font-size:22px" fill="currentColor" x="' + (x + 7) + '" y="54" text-anchor="middle"' + (r.moved[i] ? ' font-weight="bold"' : "") + ">" + d + "</text>";
        x += 20;
        if (i === n - 4 || i === n - 2) { out += '<text style="font-size:22px" fill="currentColor" x="' + (x + 3) + '" y="54" text-anchor="middle">-</text>'; x += 12; }
      });
      out += '<text class="num" x="24" y="84">' + (vi ? "chỗ × chữ số" : "place × digit") + '</text><text class="num" x="196" y="84" text-anchor="end">' + (vi ? "tổng đến đây" : "sum so far") + '</text><line class="grid" x1="24" y1="90" x2="196" y2="90"/>';
      r.rows.forEach(function (q, i) {
        var y = 107 + 19 * i, end = i === r.rows.length - 1;
        out += '<text class="lab" x="24" y="' + y + '">' + q[0] + " × " + q[1] + " = " + q[2] + '</text><text class="' + (end ? "lab a" : "lab") + '" x="196" y="' + y + '" text-anchor="end"' + (end ? ' font-weight="bold"' : "") + ">" + q[3] + "</text>";
      });
      out += '<circle class="line" cx="' + cx + '" cy="' + cy + '" r="' + R + '"/>';
      for (var k = 0; k < 10; k++) {
        var a = at(k, R - 6), b = at(k, R), c = at(k, R + 15);
        out += '<line class="grid" x1="' + t.f2(a[0]) + '" y1="' + t.f2(a[1]) + '" x2="' + t.f2(b[0]) + '" y2="' + t.f2(b[1]) + '"/>';
        if (k === m.check) out += '<circle class="line" cx="' + t.f2(c[0]) + '" cy="' + t.f2(c[1]) + '" r="11"/>';
        out += '<text class="lab" x="' + t.f2(c[0]) + '" y="' + t.f2(c[1] + 4) + '" text-anchor="middle"' + (k === m.last ? ' font-weight="bold"' : "") + ">" + k + "</text>";
      }
      var h = at(m.last, R - 12), u = [(h[0] - cx) / (R - 12), (h[1] - cy) / (R - 12)];
      out += '<line class="force" x1="' + cx + '" y1="' + cy + '" x2="' + t.f2(h[0] - 6 * u[0]) + '" y2="' + t.f2(h[1] - 6 * u[1]) + '"/>';
      out += '<path class="fill-a" d="M' + t.f2(h[0]) + " " + t.f2(h[1]) + "L" + t.f2(h[0] - 10 * u[0] - 4 * u[1]) + " " + t.f2(h[1] - 10 * u[1] + 4 * u[0]) + "L" + t.f2(h[0] - 10 * u[0] + 4 * u[1]) + " " + t.f2(h[1] - 10 * u[1] - 4 * u[0]) + 'Z"/>';
      return out + '<text class="num" x="' + cx + '" y="230" text-anchor="middle">' + (vi ? "vòng tròn nhỏ: chữ số kiểm tra" : "small ring: the check digit") + "</text>";
    },
  };
})());
