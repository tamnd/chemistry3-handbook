/* F1, chapter 4: the volume of one mole of gas against its pressure, a line through the point at 1 bar and a second
   point, and the tangent at 1 bar. The second point comes closer, and the line turns into the tangent; see figure.yaml. The
   colours are those of the chapter (figs/F1/_f1_04.py), mixed with the ink of the page. */
chbFigure("gas-chord", (function () {
  var W = 400, H = 226, GAS = "#4C7391";
  var NRT = 24.789570296023;                                  // L bar, for 1 mol at 298.15 K
  var X0 = 40, X1 = 372, Y0 = 188, Y1 = 22, LEFT = 0.5, END = 2.5, TOP = 50;

  function vol(p) { return NRT / p; }
  function X(p) { return X0 + (X1 - X0) * (p - LEFT) / (END - LEFT); }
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
      var chord = (vol(1 + v.d) - vol(1)) / v.d, tangent = -NRT;
      return { d: v.d, chord: chord, tangent: tangent, off: chord - tangent,
        say: v.d < 0.015 ? "touch" : v.d <= 0.2 ? "near" : "wide" };
    },
    draw: function (v, m, t) {
      var out = [], pts = [], i, p, end;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 10, 20, 30, 40].forEach(function (y) {
        if (y) out.push(seg("grid", LEFT, y, END, y));
        out.push(text("num", X0 - 6, Y(y) + 3.5, y, "end"));
      });
      [0.5, 1, 1.5, 2, 2.5].forEach(function (x) {
        out.push(seg("grid", x, 0, x, TOP));
        out.push(text("num", X(x), Y0 + 14, t.num(x, 1)));
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      out.push(text("lab", X1 + 8, Y0 + 30, '<tspan class="it">p</tspan> (bar)', "end"));
      out.push(text("lab", X0 + 6, Y1 - 5, '<tspan class="it">V</tspan> (L)', "start"));

      for (i = 0; i <= 100; i++) { p = LEFT + (END - LEFT) * i / 100; pts.push(t.f2(X(p)) + "," + t.f2(Y(vol(p)))); }
      out.push('<polyline fill="none" stroke-width="1.6" ' + ink("stroke", GAS) + ' points="' + pts.join(" ") + '"/>');

      // the change of the pressure and of the volume between the two points
      out.push(seg("ref", 1, vol(1 + v.d), 1, vol(1)) + seg("ref", 1, vol(1 + v.d), 1 + v.d, vol(1 + v.d)));
      // the tangent at 1 bar, dashed, and the line through the two points
      out.push(seg("alt", LEFT, vol(1) - m.tangent * 0.5, 1.95, vol(1) + m.tangent * 0.95));
      end = Math.min(END, 1 - 0.98 * vol(1) / m.chord);
      out.push(seg("path", 0.6, vol(1) - m.chord * 0.4, end, vol(1) + m.chord * (end - 1)));
      out.push('<circle class="dot-a" r="3.6" cx="' + t.f2(X(1)) + '" cy="' + t.f2(Y(vol(1))) + '"/>');
      out.push('<circle class="dot-a" r="3.6" cx="' + t.f2(X(1 + v.d)) + '" cy="' + t.f2(Y(vol(1 + v.d))) + '"/>');
      return out.join("");
    }
  };
})());
