/* F1, chapter 4: the mass that a fizzy tablet has lost, its slope at one time, and what is still to come; see figure.yaml. The
   colours are those of the chapter (figs/F1/_f1_04.py), mixed with the ink of the page. */
chbFigure("tablet-slope", (function () {
  var W = 400, H = 236, CURVE = "#5B3E8C", LEFT = "#0F6868", LOST = 500;
  var X0 = 44, X1 = 372, Y0 = 198, Y1 = 22, END = 240, TOP = 560;

  function rate(temp) { return 0.025 * Math.pow(2, (temp - 22) / 12); }
  function X(t) { return X0 + (X1 - X0) * t / END; }
  function Y(m) { return Y0 - (Y0 - Y1) * m / TOP; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function seg(c, a, b, d, e) {
    return '<line class="' + c + '" x1="' + X(a).toFixed(2) + '" y1="' + Y(b).toFixed(2) + '" x2="' + X(d).toFixed(2) + '" y2="' + Y(e).toFixed(2) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = rate(v.temp), left = LOST * Math.exp(-k * v.time);
      return { k: k, left: left, slope: k * left, ratio: 100 * k, say: left > 400 ? "start" : left > 50 ? "middle" : "end" };
    },
    draw: function (v, m, t) {
      var out = [], pts = [], i, u, gone = LOST - m.left, w, a, b;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 100, 200, 300, 400, 500].forEach(function (y) {
        if (y) out.push(seg("grid", 0, y, END, y));
        out.push(text("num", X0 - 6, Y(y) + 3.5, y, "end"));
      });
      [0, 60, 120, 180, 240].forEach(function (x) {
        out.push(seg("grid", x, 0, x, TOP));
        out.push(text("num", X(x), Y0 + 14, x));
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      out.push(text("lab", X1 + 8, Y0 + 30, '<tspan class="it">t</tspan> (s)', "end"));
      out.push(text("lab", X0 + 6, Y1 - 6, "mg", "start"));

      for (i = 0; i <= 160; i++) { u = END * i / 160; pts.push(t.f2(X(u)) + "," + t.f2(Y(LOST * (1 - Math.exp(-m.k * u))))); }
      out.push('<polyline fill="none" stroke-width="1.6" ' + ink("stroke", CURVE) + ' points="' + pts.join(" ") + '"/>');

      // what is still to come: from the curve up to the end
      out.push('<line stroke-width="2.4" ' + ink("stroke", LEFT) + ' x1="' + t.f2(X(v.time)) + '" x2="' + t.f2(X(v.time)) +
        '" y1="' + t.f2(Y(gone)) + '" y2="' + t.f2(Y(LOST)) + '"/>');

      // the tangent, 90 units long in the picture, cut at the frame
      w = 45 / Math.sqrt(Math.pow((X1 - X0) / END, 2) + Math.pow(m.slope * (Y0 - Y1) / TOP, 2));
      a = Math.max(-v.time, -w); b = Math.min(w, (TOP - gone) / m.slope);
      out.push(seg("path", v.time + a, gone + a * m.slope, v.time + b, gone + b * m.slope));
      out.push('<circle class="dot-a" r="3.6" cx="' + t.f2(X(v.time)) + '" cy="' + t.f2(Y(gone)) + '"/>');
      return out.join("");
    }
  };
})());
