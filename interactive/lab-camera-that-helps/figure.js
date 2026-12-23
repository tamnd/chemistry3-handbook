/* F5, chapter 3, the lab: ten glasses in single pictures, and a camera that mends each picture. All values are computed. The
   still twin is figs/F5/f5-03-lab.py. */
chbFigure("lab-camera-that-helps", (function () {
  var W = 440, H = 280, BLUE = "#1D4ED8", ORANGE = "#B45309";

  function enc(x) { return 255 * (x <= 0.0031308 ? 12.92 * x : 1.055 * Math.pow(x, 1 / 2.4) - 0.055); }
  function light(k, n) { return 0.8 * Math.pow(10, -k * n); }
  function gain(n, share) { return Math.pow((0.2 + 0.75 * light(0.06, 1)) / (0.2 + 0.75 * light(0.06, n)), share); }
  function number(n, share, k) { return enc(Math.min(1, gain(n, share) * light(k || 0.06, n))); }
  function hue(n, share) {
    return "rgb(" + [0.06, 0.028, 0.006].map(function (k) { return Math.round(number(n, share, k)); }).join(",") + ")";
  }
  function x(n) { return 62 + 33 * (n - 0.5); }
  function y(q) { return 250 - 130 * (q - 110) / 120; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = number(1, v.help / 100), b = number(10, v.help / 100);
      return { first: a, last: b, fall: a - b, say: v.help === 0 ? "none" : v.help === 100 ? "full" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", share = v.help / 100, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n;
      function line(s, colour, dash) {
        var d = "";
        for (var k = 1; k <= 10.001; k += 0.25) d += (d ? "L" : "M") + x(k).toFixed(1) + " " + y(number(k, s)).toFixed(1);
        return '<path d="' + d + '" fill="none" stroke-width="2.4"' + (dash ? ' stroke-dasharray="7 4"' : "") + ' style="stroke:color-mix(in srgb, ' + colour + ' 76%, var(--ink, #1a1a1a))"/>';
      }
      function text(a, b, words, how) {
        return '<text x="' + a + '" y="' + b.toFixed(1) + '" font-size="12" text-anchor="' + how + '" fill="currentColor">' + words + "</text>";
      }
      for (n = 1; n <= 10; n++) {
        out.push('<rect x="' + (x(n) - 13).toFixed(1) + '" y="16" width="26" height="42" stroke="currentColor" stroke-width="1" fill="' + hue(n, share) + '"/>');
        out.push(text(x(n), 74, String(n), "middle") + text(x(n), 90, String(Math.round(number(n, share))), "middle"));
      }
      out.push(text(8, 74, vi ? "cốc" : "glass", "start") + text(8, 90, vi ? "số đỏ" : "red", "start"));
      out.push('<path d="M62 112V250H400" fill="none" stroke="currentColor" stroke-width="1.2"/>');
      [120, 140, 160, 180, 200, 220].forEach(function (q) {
        out.push('<path d="M57 ' + y(q).toFixed(1) + 'H62" stroke="currentColor"/>' + text(54, y(q) + 4, String(q), "end"));
      });
      for (n = 1; n <= 10; n++) out.push(text(x(n), 265, String(n), "middle"));
      out.push(line(0, BLUE, false) + line(share, ORANGE, true));
      out.push(text(70, 230, vi ? "nét liền: một ảnh" : "full: one picture", "start") + text(70, 244, vi ? "nét đứt: từng ảnh" : "dashed: single pictures", "start"));
      out.push(text(432, 278, vi ? "tính toán" : "computed", "end") + text(231, 278, vi ? "số thứ tự của cốc" : "number of the glass", "middle"));
      return out.join("");
    },
  };
})());
