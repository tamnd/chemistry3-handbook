/* P1, chapter 5: one jump between two levels of hydrogen and the line that it gives; see figure.yaml. */
chbFigure("jumps-and-lines", (function () {
  var W = 400, H = 262, E1 = 13.598433, R = 10967758, X0 = 78, X1 = 318;
  // the heights are true from level 2 upward; the gap below level 2 is cut
  var LEVELS = [1, 2, 3, 4, 5, 6, 7];

  function y(n) { return n === 1 ? 180 : 18 + 122 * (E1 / (n * n) - E1 / 64) / (E1 / 4 - E1 / 64); }
  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 80%, var(--ink, #1a1a1a))"'; }
  function text(c, x, yy, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + yy + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function wave(a, b) { return 1e9 / (R * (1 / (a * a) - 1 / (b * b))); }
  // an approximate colour of the wavelength w in nm, as in figs/P1/_p1_05.py; one colour each for ultraviolet and infrared
  function colour(w) {
    if (w < 380) { return "#8B7BD8"; }
    if (w > 760) { return "#A3543F"; }
    var c = w < 440 ? [(440 - w) / 60, 0, 1] : w < 490 ? [0, (w - 440) / 50, 1] : w < 510 ? [0, 1, (510 - w) / 20] :
      w < 580 ? [(w - 510) / 70, 1, 0] : w < 645 ? [1, (645 - w) / 65, 0] : [1, 0, 0];
    return "#" + c.map(function (x) { return ("0" + Math.round(225 * Math.pow(x, 0.8)).toString(16)).slice(-2); }).join("");
  }
  function place(w) { return 20 + 360 * Math.log(w / 80) / Math.log(14000 / 80); }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      if (v.up <= v.low) { return { energy: 0, w: null, say: "none" }; }
      var part = 1 / (v.low * v.low) - 1 / (v.up * v.up), w = wave(v.low, v.up);
      return { energy: E1 * part, w: w, say: w < 380 ? "uv" : w > 760 ? "ir" : "visible" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x = 198, col = m.w ? colour(m.w) : "#6B7280";
      LEVELS.forEach(function (n) {
        var on = n === v.up || n === v.low;
        out.push('<line stroke="currentColor" stroke-width="' + (on ? 2.2 : 0.8) + '" x1="' + X0 + '" y1="' + t.f2(y(n)) + '" x2="' + X1 +
          '" y2="' + t.f2(y(n)) + '"/>');
        if (n < 4 || on) {
          var up = n < 5 ? 4 : n === Math.max(v.up, v.low) ? -2 : 9;
          out.push(text("lab", X1 + 6, t.f2(y(n) + up), "n = " + n, "start"));
          out.push(text("lab", X0 - 6, t.f2(y(n) + up), "−" + (E1 / (n * n)).toFixed(3), "end"));
        }
      });
      out.push('<path class="ref" d="M' + X0 + " 140V156l-5 4 10 4-5 4V180M" + X1 + " 140V156l-5 4 10 4-5 4V180\"/>");
      out.push(text("lab", X0 - 6, 160, "eV", "end"));
      if (m.w) {
        var a = y(v.up), b = y(v.low) - 1, head = Math.min(9, (b - a) * 0.6);
        out.push('<line stroke-width="2.4" ' + mix("stroke", col) + ' x1="' + x + '" y1="' + t.f2(a) + '" x2="' + x + '" y2="' + t.f2(b - head) + '"/>');
        out.push("<path " + mix("fill", col) + ' d="M' + x + " " + t.f2(b) + "l-" + t.f2(head * 0.5) + " -" + t.f2(head) + "h" + t.f2(head) + 'z"/>');
      }
      // all the lines between these seven levels, pale, and the chosen one
      out.push('<rect x="20" y="200" width="360" height="30" fill="#161A22"/>');
      LEVELS.forEach(function (p) {
        LEVELS.forEach(function (q) {
          if (q > p) {
            var w = wave(p, q), me = p === v.low && q === v.up;
            out.push('<line stroke="' + colour(w) + '" stroke-width="' + (me ? 3 : 1.2) + '" stroke-opacity="' + (me ? 1 : 0.45) + '" x1="' +
              t.f2(place(w)) + '" y1="200" x2="' + t.f2(place(w)) + '" y2="230"/>');
            if (me) { out.push('<path fill="currentColor" d="M' + t.f2(place(w)) + ' 199l-4 -7h8z"/>'); }
          }
        });
      });
      [100, 200, 400, 700, 2000, 10000].forEach(function (w) { out.push(text("lab", t.f2(place(w)), 243, String(w))); });
      out.push(text("lab", 200, 257, t.lang === "vi" ? "bước sóng, nm" : "wavelength, nm"));
      return decimals(out.join(""), t);
    },
  };
})());
