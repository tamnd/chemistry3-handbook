/* S15, chapter 11: an eye above or below the level reads a wrong line of the burette.
   The numbers are in figure.yaml. The still twin is figs/S15/s15-11-raise-your-eye.py. */
chbFigure("raise-your-eye", (function () {
  var W = 440, H = 280, MARK = "#0F6868", LINE = "#B45309", WATER = "#0369A1";
  var WIDE = 1.1, READING = 12.5, PER = Math.PI * WIDE * WIDE / 4;        // cm, mL, mL for one cm of the tube
  var K = 100, X = 100, Y = 140, R = K * WIDE / 2;                        // 100 units for one cm of the tube

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, more) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (more || "") + ">" + s + "</text>"; }
  function line(x1, y1, x2, y2, more) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" ' + more + "/>"; }
  function at(ml) { return Y + (ml - READING) / PER * K; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var slip = WIDE / 2 * v.h / v.d * PER;
      return { read: READING - slip, slip: -slip, say: v.h === 0 ? "level" : v.h > 0 ? "high" : "low" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k, i, y, pts = [];
      var top = 14, low = 266, edge = 'stroke="currentColor" stroke-width="1.6" fill="none"', slope = v.h / v.d, ex = 340, ey = Y - slope * (ex - X);
      for (i = -10; i <= 10; i++) pts.push((X + R * i / 10).toFixed(1) + " " + (Y - 14 * Math.pow(Math.abs(i / 10), 2.4)).toFixed(1));
      out.push('<path fill="' + WATER + '" fill-opacity="0.16" d="M' + pts.join("L") + "V" + low + "H" + (X - R) + 'Z"/>');
      out.push('<path fill="none" stroke-width="2" ' + ink("stroke", WATER) + ' d="M' + pts.join("L") + '"/>');
      out.push(line(X - R, top, X - R, low, edge) + line(X + R, top, X + R, low, edge));
      for (k = Math.ceil(10 * (READING - (Y - top) / K * PER)); k <= 10 * (READING + (low - Y) / K * PER); k++) {
        y = at(k / 10);
        out.push(line(X + R, y, X + R - (k % 10 === 0 ? 46 : k % 5 === 0 ? 32 : 20), y, 'stroke="currentColor" stroke-width="' + (k % 10 === 0 ? 1.6 : 1) + '"'));
        if (k % 10 === 0) out.push(text(X - R - 8, y + 4, String(k / 10), "end") + line(X - R, y, X - R + 12, y, 'stroke="currentColor" stroke-width="1.6"'));
      }
      /* the line of sight from the lowest point of the curve to the eye */
      var good = v.h === 0, hue = good ? MARK : LINE;
      out.push(line(X, Y, ex - 4, ey, ink("stroke", hue) + ' stroke-width="1.8"' + (good ? "" : ' stroke-dasharray="6 4"')));
      out.push('<circle cx="' + X + '" cy="' + Y + '" r="3.2" fill="currentColor"/><circle cx="' + (X + R) + '" cy="' + at(m.read).toFixed(1) + '" r="5" ' + ink("fill", hue) + "/>");
      var turn = Math.atan(slope) * 180 / Math.PI;
      out.push('<g transform="translate(' + ex + " " + ey.toFixed(1) + ") rotate(" + (-turn).toFixed(1) + ')"><path ' + edge + ' d="M30 0L6 -11Q-3 0 6 11Z"/><ellipse cx="4.5" cy="0" rx="2.6" ry="5.5" fill="currentColor"/></g>');
      out.push(text(ex + 6, ey + (ey > 130 ? -20 : 30), vi ? "mắt" : "the eye"));
      out.push(text(X + R + 12, at(m.read) + (v.h > 0 ? 20 : -11), t.num(m.read, 2) + " mL", "start"));
      out.push(text(428, v.h < 0 ? 22 : 270, vi ? "mắt vẽ gần hơn thực tế" : "the eye is drawn too near", "end"));
      return out.join("");
    },
  };
})());
