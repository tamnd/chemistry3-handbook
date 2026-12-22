/* F1, chapter 7: the technetium in a column that is washed at eight, again h hours later, and at eight on the next morning. In percent of the
   highest amount after the first wash. Constants of Mo-99 and Tc-99m from lnhb. The still twin is figs/F1/f1-07-generator-curve.py. */
chbFigure("second-wash", (function () {
  var W = 420, H = 262, X0 = 40, Y0 = 212, DX = 14, DY = 1.62, DAY = 24, CB = "#B3471B";
  var K1 = Math.LN2 / (2.7479 * 24), K2 = Math.LN2 / 6.0067, TOP = Math.log(K2 / K1) / (K2 - K1);
  function gap(t) { return Math.exp(-K1 * t) - Math.exp(-K2 * t); }
  function filled(t) { return 100 * gap(t) / gap(TOP); }
  function X(t) { return X0 + DX * t; }
  function Y(p) { return Y0 - DY * p; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, more) {
    return "<text " + (c ? 'class="' + c + '" ' : "") + (more || "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(more, x1, y1, x2, y2) {
    return "<line " + more + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>';
  }
  function path(f, from, to, more) {
    var d = [], n = Math.max(2, Math.ceil((to - from) * 4)), i, t;
    for (i = 0; i <= n; i++) { t = from + (to - from) * i / n; d.push((i ? "L" : "M") + X(t).toFixed(1) + " " + Y(f(t)).toFixed(1)); }
    return '<path fill="none" ' + more + ' d="' + d.join("") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var one = filled(v.h), two = Math.exp(-K1 * v.h) * filled(DAY - v.h);
      return { one: one, two: two, sum: one + two, say: v.h < 6 ? "early" : v.h > 18 ? "late" : "middle" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", i, p, right = v.h < 9;
      for (i = 0; i <= DAY; i += 6) out.push(line('class="tick"', X(i), Y0, X(i), Y0 + 4), text("num", X(i), Y0 + 16, ((8 + i) % 24) + ":00"));
      for (p = 0; p <= 100; p += 25) out.push(line('class="grid"', X0, Y(p), X(DAY), Y(p)), text("num", X0 - 7, Y(p) + 3.5, p, "end"));
      out.push(line('class="axis"', X0, Y0, X(DAY) + 6, Y0), line('class="axis"', X0, Y0, X0, Y(100) - 8));
      out.push(text("lab", X(DAY), Y0 + 34, vi ? "giờ trong ngày" : "time of the day", "end"), text("lab", X0 - 8, Y(100) - 14, vi ? "phần trăm lượng cao nhất" : "percent of the highest amount", "start"));
      out.push(path(filled, v.h, DAY, 'stroke="currentColor" stroke-width="1.1" stroke-dasharray="4 3"'));
      out.push(path(filled, 0, v.h, 'stroke-width="2.4" ' + ink("stroke", CB)), line('stroke-width="2.4" ' + ink("stroke", CB), X(v.h), Y(m.one), X(v.h), Y0));
      out.push(path(function (s) { return Math.exp(-K1 * v.h) * filled(s - v.h); }, v.h, DAY, 'stroke-width="2.4" ' + ink("stroke", CB)));
      out.push('<circle r="4.5" ' + ink("fill", CB) + ' cx="' + X(v.h).toFixed(1) + '" cy="' + Y(m.one).toFixed(1) + '"/>');
      out.push('<circle r="4.5" ' + ink("fill", CB) + ' cx="' + X(DAY).toFixed(1) + '" cy="' + Y(m.two).toFixed(1) + '"/>');
      out.push(text("num", X(v.h) + (right ? 38 : -7), Y(5), vi ? "rửa lần hai" : "second wash", right ? "start" : "end"));
      return out.join("");
    },
  };
})());
