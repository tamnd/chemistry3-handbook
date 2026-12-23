/* P3, chapter 2: one mole of air at 293 K is pushed from 1 bar to a higher pressure, without heat or slowly in a bath; see figure.yaml.
   The colours are those of figs/P3/p3-02-bicycle-pump.py. */
chbFigure("bicycle-pump", (function () {
  var W = 400, H = 240, R = 8.314462618, T1 = 293, V1 = R * T1 / 100, CV = 20.8, G = 1.4;
  var COOL = "#1D4ED8", HOT = "#BE123C", GREY = "#64748B", X0 = 150, X1 = 380, Y0 = 196, Y1 = 26;

  function X(v) { return X0 + (X1 - X0) * v / 26; }
  function Y(p) { return Y0 - (Y0 - Y1) * p / 3.3; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function rect(x, y, w, h, hex, o) { return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" fill="' + hex + '" fill-opacity="' + o + '"/>'; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var hot = v.way === 1, k = hot ? T1 * Math.pow(v.p, (G - 1) / G) : T1, part = k / T1 / v.p;
      return { kelvin: k, part: part, work: hot ? CV * (k - T1) : R * T1 * Math.log(v.p), say: v.p === 1 ? "start" : hot ? "wrapped" : "bath" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], hot = v.way === 1, base = 196, h = 150 * m.part, i, x, y;
      function curve(e, last) { var q = [], j, z; for (j = 0; j <= 40; j++) { z = last + (1 - last) * j / 40; q.push(t.f2(X(V1 * z)) + "," + t.f2(Y(Math.pow(z, -e)))); } return q.join(" "); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(rect(40, base - h, 46, h, hot ? HOT : COOL, hot ? 0.12 + 0.45 * (m.kelvin - T1) / 108 : 0.15));
      for (i = 0; i < 12; i++) {
        x = 46 + 32 * ((i * 0.7549 + 0.4) % 1); y = base - 6 - (h - 12) * ((i * 0.5698 + 0.2) % 1);
        out.push('<circle r="2.2" ' + ink("fill", GREY) + ' cx="' + t.f2(x) + '" cy="' + t.f2(y) + '"/><circle r="2.2" ' + ink("fill", GREY) + ' cx="' + t.f2(x + 3.1) + '" cy="' + t.f2(y + 1.6) + '"/>');
      }
      out.push('<path fill="none" stroke-width="2" ' + ink("stroke", GREY) + ' d="M40 28V196H86V28"/>', rect(41, base - h - 8, 44, 8, GREY, 0.85));
      out.push('<line stroke-width="3" ' + ink("stroke", GREY) + ' x1="63" y1="' + t.f2(base - h - 8) + '" x2="63" y2="' + t.f2(Math.max(20, base - h - 60)) + '"/>');
      out.push(text("lab", 63, 214, Math.round(m.kelvin) + " K"));
      [0, 1, 2, 3].forEach(function (p) {
        if (p) out.push(line("grid", X0, Y(p), X1, Y(p)));
        out.push(text("num", X0 - 6, Y(p) + 3.5, p, "end"));
      });
      [0, 10, 20].forEach(function (z) { out.push(text("num", X(z), Y0 + 14, z)); });
      out.push(line("axis", X0, Y0, X1 + 8, Y0), line("axis", X0, Y0, X0, Y1 - 8));
      out.push(text("lab", X0 + 8, Y1 - 10, vi ? "áp suất (bar)" : "pressure (bar)", "start"), text("lab", X1 + 8, Y0 + 32, vi ? "thể tích (L)" : "volume (L)", "end"));
      // Both whole paths to 3 bar in thin lines, and the walked part in a thick one.
      out.push('<polyline fill="none" stroke-width="1.1" stroke-dasharray="4 3" ' + ink("stroke", HOT) + ' points="' + curve(G, Math.pow(3, -1 / G)) + '"/>');
      out.push('<polyline fill="none" stroke-width="1.1" stroke-dasharray="4 3" ' + ink("stroke", COOL) + ' points="' + curve(1, 1 / 3) + '"/>');
      out.push('<polyline fill="none" stroke-width="2.6" ' + ink("stroke", hot ? HOT : COOL) + ' points="' + curve(hot ? G : 1, m.part) + '"/>');
      out.push(text("num", X(17.5), Y(1.85), vi ? "không có nhiệt" : "no heat", "start"), text("num", X(8.6), Y(1.35), vi ? "bể 20 °C" : "bath, 20 °C", "end"));
      out.push('<circle class="dot-b" r="3.4" cx="' + t.f2(X(V1)) + '" cy="' + t.f2(Y(1)) + '"/><circle class="dot-a" r="5" cx="' + t.f2(X(V1 * m.part)) + '" cy="' + t.f2(Y(v.p)) + '"/>');
      return out.join("");
    }
  };
})());
