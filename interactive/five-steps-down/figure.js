/* S15, chapter 8: a bar that keeps the same part of itself in each step. The numbers are in figure.yaml.
   The still twin is figs/S15/s15-08-five-steps-down.py. */
chbFigure("five-steps-down", (function () {
  var W = 440, H = 240, FOOT = 200, HIGH = 1.6, MADE = "#15803D";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, more) { return '<text class="lab" x="' + x + '" y="' + y.toFixed(1) + '" text-anchor="middle"' + (more || "") + ">" + s + "</text>"; }
  function part(v, k) { return 100 * Math.pow(v.q / 100, k); }
  function show(t, x) { return t.num(x, Math.abs(x - Math.round(x)) < 1e-9 ? 0 : 1); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var left = part(v, v.k);
      return { left: left, lost: v.k ? part(v, v.k - 1) - left : 0, say: v.k === 0 ? "start" : v.k < 5 ? "down" : "end" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k, x, now, was, y;
      for (k = 0; k <= 5; k++) {
        x = 40 + 72 * k;
        out.push(text(x, FOOT + 20, k ? (vi ? "bước " : "step ") + k : vi ? "bắt đầu" : "start"));
        if (k > v.k) continue;
        now = part(v, k); was = k ? part(v, k - 1) : now; y = FOOT - HIGH * now;
        if (k) {
          out.push('<rect class="axis" fill="none" stroke-dasharray="4 3" x="' + (x - 20) + '" y="' + (FOOT - HIGH * was).toFixed(1) + '" width="40" height="' + (HIGH * (was - now)).toFixed(1) + '"/>');
          out.push(text(x, FOOT - HIGH * was - 7, "\u2212" + show(t, was - now)));
        }
        out.push("<rect " + ink("fill", MADE) + ' fill-opacity="0.45" x="' + (x - 20) + '" y="' + y.toFixed(1) + '" width="40" height="' + (HIGH * now).toFixed(1) + '"/>');
        out.push(text(x, now > 14 ? FOOT - HIGH * now / 2 + 5 : FOOT - 4, show(t, now)));
      }
      out.push('<line class="axis" x1="12" y1="' + FOOT + '" x2="' + (W - 12) + '" y2="' + FOOT + '"/>');
      return out.join("");
    },
  };
})());
