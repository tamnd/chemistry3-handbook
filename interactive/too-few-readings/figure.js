/* F1, chapter 10: a tone of 3 Hz, read r times in a second, and the slowest tone that goes through the same points. The colours are
   those of the chapter (figs/F1/_f1_10.py), mixed with the ink of the page. */
chbFigure("too-few-readings", (function () {
  var W = 400, H = 200, FIRST = "#2F6690", SECOND = "#B3471B", X0 = 22, X1 = 386, CY = 86, R = 62, TONE = 3, TURN = 2 * Math.PI;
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
      // the frequency goes down by whole rounds until it lies in the window from 0 to r/2, for the first shadow only
      var rest = TONE % v.r, slow = Math.min(rest, v.r - rest);
      return { limit: v.r / 2, slow: slow, say: slow === 0 ? "still" : v.r > 2 * TONE ? "enough" : v.r === 2 * TONE ? "edge" : "wrong" };
    },
    draw: function (v, m, t) {
      var out = [], i, s, tone = [], slow = [];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(seg("ref", X0, CY, X1, CY));
      for (i = 0; i <= 500; i++) {
        s = i / 250;
        tone.push(t.f2(X(s)) + "," + t.f2(CY - R * Math.cos(TURN * TONE * s)));
        slow.push(t.f2(X(s)) + "," + t.f2(CY - R * Math.cos(TURN * m.slow * s)));
      }
      out.push(line(tone, FIRST, 1.2));
      if (m.slow !== TONE) out.push(line(slow, SECOND, 1.6, true));
      for (i = 0; i <= 2 * v.r; i++) out.push(dot(X(i / v.r), CY - R * Math.cos(TURN * TONE * i / v.r), 3.6, SECOND));
      out.push(seg("axis", X0, 164, X1, 164));
      [0, 0.5, 1, 1.5, 2].forEach(function (k) { out.push(seg("tick", X(k), 164, X(k), 168), text("num", X(k), 180, t.num(k, 1))); });
      out.push(text("lab", X1, 194, '<tspan class="it">t</tspan> (s)', "end"));
      return out.join("");
    }
  };
})());
