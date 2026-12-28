/* P3, chapter 2: one mole of an ideal gas at 300 K between 3 bar and 1 bar, against stairs of the outer pressure; see figure.yaml.
   The colours are those of figs/P3/p3-02-area-under-push.py. */
chbFigure("area-under-push", (function () {
  var W = 400, H = 240, RT = 8.314462618 * 300, X0 = 44, X1 = 376, Y0 = 196, Y1 = 26;
  var WORK = "#1D4ED8", HOT = "#BE123C";

  function X(v) { return X0 + (X1 - X0) * (v - 6) / 20; }
  function Y(p) { return Y0 - (Y0 - Y1) * p / 3.3; }
  function L(p) { return RT / (100 * p); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function rect(x, y, w, h, hex, o) { return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" fill="' + hex + '" fill-opacity="' + o + '"/>'; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = Math.pow(3, 1 / v.steps), one = v.steps * RT * (v.way === 1 ? 1 - 1 / r : r - 1) / 1000, best = RT * Math.log(3) / 1000;
      return { work: one, best: best, gap: Math.abs(best - one), say: v.steps === 1 ? (v.way === 1 ? "one" : "back") : v.steps < 10 ? "some" : "many" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], pts = [], i, a, b, p, hex = v.way === 1 ? WORK : HOT, area;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 1, 2, 3].forEach(function (y) {
        if (y) out.push(line("grid", X0, Y(y), X1, Y(y)));
        out.push(text("num", X0 - 6, Y(y) + 3.5, y, "end"));
      });
      [10, 15, 20, 25].forEach(function (x) { out.push(line("grid", X(x), Y0, X(x), Y1), text("num", X(x), Y0 + 14, x)); });
      // The stairs, from 3 bar to 1 bar. On the way out the pressure outside is that of the end of a step, on the way back that of its start.
      for (i = 0; i < v.steps; i++) {
        a = 3 * Math.pow(1 / 3, i / v.steps);
        b = 3 * Math.pow(1 / 3, (i + 1) / v.steps);
        p = v.way === 1 ? b : a;
        pts.push(t.f2(X(L(a))) + "," + t.f2(Y(p)), t.f2(X(L(b))) + "," + t.f2(Y(p)));
      }
      area = [t.f2(X(L(3))) + "," + Y0].concat(pts, [t.f2(X(L(1))) + "," + Y0]);
      out.push('<polygon points="' + area.join(" ") + '" fill="' + hex + '" fill-opacity="0.22"/>');
      out.push('<polyline fill="none" stroke-width="2.4" ' + ink("stroke", hex) + ' points="' + pts.join(" ") + '"/>');
      p = [];
      for (i = 0; i <= 60; i++) { a = L(3) + (L(1) - L(3)) * i / 60; p.push(t.f2(X(a)) + "," + t.f2(Y(RT / 100 / a))); }
      out.push('<polyline class="axis" fill="none" stroke-width="1.4" points="' + p.join(" ") + '"/>');
      [3, 1].forEach(function (q) { out.push('<circle class="dot" r="3.6" cx="' + t.f2(X(L(q))) + '" cy="' + t.f2(Y(q)) + '"/>'); });
      out.push(line("axis", X0, Y0, X1 + 8, Y0), line("axis", X0, Y0, X0, Y1 - 8));
      out.push(text("lab", X0 + 8, Y1 - 10, vi ? "áp suất bên ngoài (bar)" : "pressure outside (bar)", "start"));
      out.push(text("lab", X1 + 8, Y0 + 32, vi ? "thể tích (L)" : "volume (L)", "end"));
      out.push(text("lab", X(16), Y(0.35), m.work.toFixed(2) + " kJ"));
      return decimals(out.join(""), t);
    }
  };
})());
