/* F1, chapter 10: two tones of the amplitude 1, one of 10 Hz and one that is faster by d, and their sum with its slow factor. The
   colours are those of the chapter (figs/F1/_f1_10.py), mixed with the ink of the page. */
chbFigure("beat-of-two", (function () {
  var W = 400, H = 256, FIRST = "#2F6690", SECOND = "#B3471B", SUM = "#0F6868", X0 = 30, X1 = 388, TURN = 2 * Math.PI;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function seg(c, x1, y1, x2, y2, style) {
    return '<line class="' + c + '" x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (style ? ' style="' + style + '"' : "") + "/>";
  }
  function line(points, hex, width, dash) {
    return '<polyline fill="none" stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="5 4"' : "") + ' style="' + ink("stroke", hex) + '" points="' + points.join(" ") + '"/>';
  }
  function dot(x, y, r, hex) { return '<circle cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '" r="' + r + '" style="' + ink("fill", hex) + '"/>'; }

  function X(s) { return X0 + (X1 - X0) * s / 2; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { fast: 10 + v.d, gap: v.d > 0 ? 1 / v.d : 0, half: v.d > 0 ? 0.5 / v.d : 0,
        say: v.d === 0 ? "same" : v.d <= 2.5 ? "beat" : "quick" };
    },
    draw: function (v, m, t) {
      var out = [], i, s, one = [], two = [], sum = [], up = [], down = [], env;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i <= 900; i++) {
        s = i / 450;
        one.push(t.f2(X(s)) + "," + t.f2(32 - 18 * Math.cos(TURN * 10 * s)));
        two.push(t.f2(X(s)) + "," + t.f2(80 - 18 * Math.cos(TURN * (10 + v.d) * s)));
        sum.push(t.f2(X(s)) + "," + t.f2(166 - 24 * (Math.cos(TURN * 10 * s) + Math.cos(TURN * (10 + v.d) * s))));
        env = 48 * Math.cos(Math.PI * v.d * s);
        up.push(t.f2(X(s)) + "," + t.f2(166 - env));
        down.push(t.f2(X(s)) + "," + t.f2(166 + env));
      }
      [32, 80, 166].forEach(function (y) { out.push(seg("ref", X0, y, X1, y)); });
      out.push(line(one, FIRST, 1.2), line(two, SECOND, 1.2), line(sum, SUM, 1.3));
      if (v.d > 0) out.push(line(up, SUM, 0.8, true), line(down, SUM, 0.8, true));
      out.push(text("num", 16, 36, "1"), text("num", 16, 84, "2"), text("num", 16, 170, "1+2"));
      out.push(seg("axis", X0, 222, X1, 222));
      [0, 0.5, 1, 1.5, 2].forEach(function (k) {
        out.push(seg("tick", X(k), 222, X(k), 226));
        out.push(text("num", X(k), 238, t.num(k, 1)));
      });
      out.push(text("lab", X1, 249, '<tspan class="it">t</tspan> (s)', "end"));
      return out.join("");
    }
  };
})());
