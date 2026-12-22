/* F2, chapter 6: a flask with boiling water under a condenser. The slider is the heat, and the ring climbs with it. Above 300 W
   the condenser is at its end and vapour leaves. The still twin is figs/F2/f2-06-reflux-ring.py. */
chbFigure("reflux-ring", (function () {
  var W = 420, H = 300, HV = 2257, ROOM = 300, X = 150, LOW = 176, TOP = 40, HOT = "#B3471B", COLD = "#3B78A8", WATER = "#1D4ED8";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 72%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '" ' + (extra || "") + ">" + s + "</text>";
  }
  function line(d, w) { return '<path fill="none" stroke="currentColor" stroke-width="' + (w || 1.6) + '" d="' + d + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var share = Math.min(1, v.p / ROOM);
      return { up: v.p * 600 / HV, ring: 100 * share, lost: Math.max(0, v.p - ROOM) * 600 / HV,
        say: v.p > ROOM ? "out" : share > 0.5 ? "high" : share > 1 / 3 ? "watch" : share < 0.1 ? "low" : "right" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], y = LOW - (LOW - TOP) * m.ring / 100, k, n, z, x, top = v.p > ROOM ? 22 : y;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the jacket with cooling water, the flask and its water
      out.push('<rect x="' + (X - 24) + '" y="' + TOP + '" width="48" height="' + (LOW - TOP) + '" fill="' + WATER + '" fill-opacity="0.2"/>');
      out.push('<rect class="bg" x="' + (X - 9) + '" y="18" width="18" height="' + (LOW - 10) + '"/>');
      out.push('<path fill="' + COLD + '" fill-opacity="0.45" d="M' + (X - 45) + " 250A46 46 0 0 0 " + (X + 45) + " 250z" + '"/>');
      if (v.p) {
        out.push('<path fill="' + HOT + '" fill-opacity="0.28" d="M' + (X - 9) + " " + top.toFixed(1) + "H" + (X + 9) + "V186H" + (X + 13) + "V204.6A46 46 0 0 1 " + (X + 45) + " 250H" + (X - 45) + "A46 46 0 0 1 " + (X - 13) + " 204.6V186H" + (X - 9) + 'z"/>');
        for (z = LOW - 4, k = 0; z > top + 3; z -= 9, k++) out.push('<circle ' + ink("fill", COLD) + ' cx="' + (X + (k % 2 ? 6 : -6)) + '" cy="' + z + '" r="2.4"/>');
      }
      out.push(line("M" + (X - 13) + " 186V204.6A46 46 0 1 0 " + (X + 13) + " 204.6V186", 2));
      out.push(line("M" + (X - 9) + " 18V186M" + (X + 9) + " 18V186"));
      out.push(line("M" + (X - 9) + " " + (TOP - 5) + "L" + (X - 24) + " " + TOP + "V" + LOW + "L" + (X - 9) + " " + (LOW + 5) + "M" + (X + 9) + " " + (TOP - 5) + "L" + (X + 24) + " " + TOP + "V" + (TOP + 10) + "H" + (X + 40) + "M" + (X + 40) + " " + (TOP + 18) + "H" + (X + 24) + "V" + (LOW - 18) + "H" + (X + 40) + "M" + (X + 40) + " " + (LOW - 10) + "H" + (X + 24) + "V" + LOW + "L" + (X + 9) + " " + (LOW + 5)));
      out.push('<path fill="none" stroke-width="2.4" ' + ink("stroke", WATER) + ' d="M' + (X + 74) + " " + (LOW - 14) + "H" + (X + 46) + "m7 -5l-7 5l7 5M" + (X + 46) + " " + (TOP + 14) + "H" + (X + 74) + 'm-7 -5l7 5l-7 5"/>');
      out.push(text("lab", X + 80, LOW - 9, vi ? "nước vào" : "water in", "start", ink("fill", WATER)));
      out.push(text("lab", X + 80, TOP + 19, vi ? "nước ra" : "water out", "start", ink("fill", WATER)));
      // the lowest third and the middle as marks on the left
      for (k = 1; k <= 2; k++) {
        z = LOW - (LOW - TOP) * (k === 1 ? 1 / 3 : 1 / 2);
        out.push('<line class="grid" x1="' + (X - 60) + '" x2="' + (X - 27) + '" y1="' + z.toFixed(1) + '" y2="' + z.toFixed(1) + '"/>');
        out.push(text("tick", X - 64, z + 4, k === 1 ? (vi ? "một phần ba" : "one third") : (vi ? "ở giữa" : "the middle"), "end"));
      }
      if (v.p && v.p <= ROOM) {
        out.push('<path fill="none" stroke-width="2.4" ' + ink("stroke", HOT) + ' d="M' + (X - 46) + " " + y.toFixed(1) + "H" + (X - 27) + '"/>');
      }
      // vapour in the room
      n = Math.round(m.lost * 1.2);
      for (k = 0; k < n; k++) {
        x = X + ((k * k * 13) % 97 - 48);
        out.push('<circle ' + ink("fill", HOT) + ' cx="' + x + '" cy="' + (5 + (k * 7) % 11) + '" r="2.4"/>');
      }
      if (n) out.push(text("lab", X + 80, 16, vi ? "hơi ra phòng" : "vapour in the room", "start", ink("fill", HOT)));
      out.push(text("lab", 300, 236, vi ? "nước: 100 °C" : "water: 100 °C", "start"));
      out.push(text("lab", 300, 256, v.p + " W", "start", ink("fill", HOT)));
      return out.join("");
    },
  };
})());
