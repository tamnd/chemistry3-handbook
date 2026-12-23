/* S14, chapter 3: a crystal that the reader turns in the beam, the waves of its first layers, and the counter; the numbers are in
   figure.yaml. The still twin is figs/S14/s14-03-layers-in-step.py. */
chbFigure("layers-in-step", (function () {
  var W = 420, H = 300, RAY = "#6D28D9", BLUE = "#1D4ED8", RED = "#BE123C", MARK = "#0F6868", RAD = Math.PI / 180, PER = 564.02 / 110;

  function text(x, y, s, anchor) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function lift(c) { return 'stroke="' + c + '" style="stroke:color-mix(in srgb, ' + c + ' 76%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var late = PER * Math.sin(v.angle * RAD), low = v.layers * Math.sin(Math.PI * late);
      var part = Math.abs(low) < 1e-9 ? 1 : Math.pow(Math.sin(Math.PI * v.layers * late) / low, 2);
      return { late: late, counter: 100 * part, say: part > 0.8 ? "yes" : part > 0.08 ? "some" : "no" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the beam stays level; the crystal turns by the angle, and the reflected ray by twice the angle
      var X = 104, Y = 150, a = v.angle * RAD, show = Math.min(v.layers, 6), i, k;
      out.push('<g transform="rotate(' + t.f2(-v.angle) + " " + X + " " + Y + ')">');
      for (k = 0; k < show; k++) {
        for (i = -3; i <= 3; i++) {
          var plus = (i + k) % 2 === 0;
          out.push('<circle cx="' + (X + 21 * i) + '" cy="' + (Y + 21 * k) + '" r="' + (plus ? 5 : 8) + '" fill="' + (plus ? RED : BLUE) + '"/>');
        }
      }
      out.push("</g>");
      out.push('<line x1="6" y1="' + Y + '" x2="' + X + '" y2="' + Y + '" stroke-width="3" ' + lift(RAY) + "/>");
      out.push('<line x1="' + X + '" y1="' + Y + '" x2="' + t.f2(X + 100 * Math.cos(2 * a)) + '" y2="' + t.f2(Y - 100 * Math.sin(2 * a)) + '" stroke-width="3" opacity="' +
        t.f2(0.12 + 0.88 * m.counter / 100) + '" ' + lift(RAY) + "/>");
      // the waves of the first layers
      var x0 = 252, x1 = 412, long = 40, rows = Math.min(v.layers, 6), dy = 34;
      for (k = 0; k < rows; k++) {
        var y = 34 + dy * k, d = "";
        for (i = 0; i <= 80; i++) d += (i ? "L" : "M") + t.f1(x0 + (x1 - x0) * i / 80) + " " + t.f1(y - 12 * Math.sin(2 * Math.PI * ((x1 - x0) * i / 80 / long - k * m.late)));
        out.push('<path d="' + d + '" fill="none" stroke-width="2" ' + lift(RAY) + "/>");
        out.push(text(x0 - 6, y + 5, (vi ? "lớp " : "layer ") + (k + 1), "end"));
      }
      for (i = 0; i < 4; i++) out.push('<line class="grid" x1="' + (x0 + 10 + 40 * i) + '" x2="' + (x0 + 10 + 40 * i) + '" y1="16" y2="' + (34 + dy * (rows - 1) + 16) + '" stroke-dasharray="3 3"/>');
      out.push('<rect x="100" y="262" width="312" height="20" fill="none" stroke="currentColor"/>');
      out.push('<rect x="100" y="262" width="' + t.f1(3.12 * m.counter) + '" height="20" fill="' + MARK + '"/>');
      out.push(text(92, 277, vi ? "máy đếm" : "counter", "end"));
      return out.join("");
    },
  };
})());
