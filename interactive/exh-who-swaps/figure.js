/* A2, chapter 9: one ethanol and seven molecules of heavy water that swap their hydrogens, two at a time; see figure.yaml. */
chbFigure("exh-who-swaps", (function () {
  var W = 460, H = 270, RED = "#BE123C", U = 21;
  var WATER = [[52, 44, 10], [178, 36, -20], [320, 44, 30], [408, 118, -15], [58, 224, -12], [212, 232, 20], [360, 224, 5]];
  var FRAME = [["H", -1.95, 0], ["H", -1.1, 0.88], ["H", -1.1, -0.88], ["C", -1.1, 0], ["H", 0, 0.88], ["H", 0, -0.88], ["C", 0, 0], ["O", 1.1, 0]];
  var CX = 190, CY = 134;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function run(v) {
    var x = Math.round(v.lot) * 7919 + 17, held = ["H"], i, k, a, b, m, n, silent = 0, last = null, s, step = Math.round(v.step);
    function lot(q) { x = (x * 1103 + 12345) % 65536; return Math.floor(x * q / 65536); }
    for (i = 0; i < 14; i++) held.push("D");
    for (k = 1; k <= step; k++) {
      if (k % 2) { a = 0; b = 1 + lot(14); }
      else { m = lot(7); n = (m + 1 + lot(6)) % 7; a = 1 + 2 * m + lot(2); b = 1 + 2 * n + lot(2); }
      s = held[a]; held[a] = held[b]; held[b] = s;
      last = [a, b];
      if (held[0] === "D") silent += 1;
    }
    return { held: held, silent: silent, last: last, step: step };
  }
  function place(slot) {
    if (!slot) return [CX + 2.55 * U * 0.68, CY - 0.9 * U * 0.68];
    var w = WATER[Math.floor((slot - 1) / 2)], a = w[2] * Math.PI / 180, u = (slot % 2 ? -0.72 : 0.72) * U, y = 0.58 * U;
    return [w[0] + u * Math.cos(a) - y * Math.sin(a), w[1] + u * Math.sin(a) + y * Math.cos(a)];
  }
  function ball(x, y, s, ring, t) {
    var small = s === "H" || s === "D", r = small ? 8.2 : 11.5, fill = { H: "#FFFFFF", D: "#CBD0D8", C: "#4B5563", O: "#DC2626" }[s];
    return (ring ? '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="' + (r + 3.6) + '" fill="none" stroke-width="2.4" ' + ink("stroke", RED) + "/>" : "") +
      '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="' + r + '" fill="' + fill + '" stroke="#374151" stroke-width="0.9"/>' +
      '<text x="' + t.f2(x) + '" y="' + t.f2(y + 4) + '" text-anchor="middle" font-size="11" fill="' + (small ? "#111827" : "#FFFFFF") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = run(v), at = r.held.indexOf("H");
      return { silent: r.silent, own: Math.floor((r.step + 1) / 2), held: r.held, last: r.last, say: !r.step ? "start" : !at ? "back" : r.step < 6 ? "water" : "long" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], p, q, d, mx, my, k;
      if (m.last) {
        p = place(m.last[0]); q = place(m.last[1]); d = Math.hypot(q[0] - p[0], q[1] - p[1]);
        mx = (p[0] + q[0]) / 2 + 0.16 * (q[1] - p[1]); my = (p[1] + q[1]) / 2 - 0.16 * (q[0] - p[0]);
        out.push('<path d="M' + t.f2(p[0]) + " " + t.f2(p[1]) + " Q" + t.f2(mx) + " " + t.f2(my) + " " + t.f2(q[0]) + " " + t.f2(q[1]) +
          '" fill="none" stroke-width="2" stroke-dasharray="' + (d > 60 ? "6 4" : "4 3") + '" ' + ink("stroke", "#1D4ED8") + "/>");
      }
      FRAME.forEach(function (a) { out.push(ball(CX + a[1] * U, CY - a[2] * U, a[0], false, t)); });
      WATER.forEach(function (w) { out.push(ball(w[0], w[1], "O", false, t)); });
      for (k = 0; k < 15; k++) { p = place(k); out.push(ball(p[0], p[1], m.held[k], m.held[k] === "H", t)); }
      return out.join("");
    },
  };
})());
