/* F1, chapter 4: a slope from two readings of the curve exp(-0.1 t), one before and one after 10 min. Each reading has an
   error of 0.01, so the slope lies in a fan. Far apart, the fan is narrow, but the line leaves the curve; see figure.yaml. The
   colours are those of the chapter (figs/F1/_f1_04.py), mixed with the ink of the page. */
chbFigure("slope-step", (function () {
  var W = 400, H = 226, CURVE = "#4C7391", K = 0.1, ERR = 0.01, MID = 10;
  var X0 = 40, X1 = 372, Y0 = 188, Y1 = 22, END = 24, TOP = 1.05;

  function val(t) { return Math.exp(-K * t); }
  function X(t) { return X0 + (X1 - X0) * t / END; }
  function Y(q) { return Y0 - (Y0 - Y1) * q / TOP; }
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
      var h = v.span / 2, slope = (val(MID + h) - val(MID - h)) / v.span, exact = -K * val(MID);
      var noise = Math.SQRT2 * ERR / v.span, bend = Math.abs(slope - exact), both = Math.sqrt(noise * noise + bend * bend);
      return { h: h, slope: slope, noise: 1000 * noise, bend: 1000 * bend, both: 1000 * both,
        say: v.span < 6.5 ? "close" : v.span <= 11 ? "good" : "far" };
    },
    draw: function (v, m, t) {
      var out = [], pts = [], i, u, a = MID - m.h, b = MID + m.h, mid = (val(a) + val(b)) / 2, w = 9.5;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 0.25, 0.5, 0.75, 1].forEach(function (y) {
        if (y) out.push(seg("grid", 0, y, END, y));
        out.push(text("num", X0 - 6, Y(y) + 3.5, t.num(y, 2), "end"));
      });
      [0, 5, 10, 15, 20].forEach(function (x) {
        out.push(seg("grid", x, 0, x, TOP));
        out.push(text("num", X(x), Y0 + 14, x));
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      out.push(text("lab", X1 + 8, Y0 + 30, '<tspan class="it">t</tspan> (min)', "end"));

      for (i = 0; i <= 120; i++) { u = END * i / 120; pts.push(t.f2(X(u)) + "," + t.f2(Y(val(u)))); }
      out.push('<polyline fill="none" stroke-width="1.6" ' + ink("stroke", CURVE) + ' points="' + pts.join(" ") + '"/>');

      // the fan: the slope with its error up and down, dashed, and the line through the two points
      [m.slope - m.noise / 1000, m.slope + m.noise / 1000].forEach(function (s) {
        out.push(seg("alt", MID - w, mid - s * w, MID + w, mid + s * w));
      });
      out.push(seg("path", MID - w, mid - m.slope * w, MID + w, mid + m.slope * w));
      [a, b].forEach(function (x) {
        out.push('<circle class="dot-a" r="3.6" cx="' + t.f2(X(x)) + '" cy="' + t.f2(Y(val(x))) + '"/>');
      });
      return out.join("");
    }
  };
})());
