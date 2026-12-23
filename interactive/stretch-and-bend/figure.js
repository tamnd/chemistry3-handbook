/* A2, chapter 5: the three vibrations of water, to turn in space; see figure.yaml. */
chbFigure("stretch-and-bend", (function () {
  var S = chbSpace, W = 420, H = 230, PURPLE = "#86198F", SCALE = 78, FAR = 0.3, RATIO = 1.008 / 15.995;
  var O = [0, 0.1173, 0], A = [-0.7572, -0.4692, 0], B = [0.7572, -0.4692, 0], NOTES = [3657, 3756, 1595];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function arrow(x1, y1, x2, y2, hex, w) {
    var a = Math.atan2(y2 - y1, x2 - x1), n = 4 + 2 * w, p = function (s) { return (x2 - n * Math.cos(a + s)).toFixed(2) + "," + (y2 - n * Math.sin(a + s)).toFixed(2); };
    return line("", x1, y1, x2 - 0.6 * n * Math.cos(a), y2 - 0.6 * n * Math.sin(a), ' stroke-width="' + w + '" ' + ink("stroke", hex)) +
      '<polygon ' + ink("fill", hex) + ' points="' + x2.toFixed(2) + "," + y2.toFixed(2) + " " + p(0.42) + " " + p(-0.42) + '"/>';
  }
  var FILL = { H: "#FFFFFF", D: "#FFFFFF", C: "#4B5563", N: "#1D4ED8", O: "#BE123C" };
  function ball(x, y, r, who) {
    return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" fill="' + FILL[who] + '" stroke="#1F2328" stroke-width="1"/>' +
      '<text x="' + x.toFixed(1) + '" y="' + (y + 4.5).toFixed(1) + '" text-anchor="middle" style="font-size:13px" fill="' + (who === "H" || who === "D" ? "#1F2328" : "#FFFFFF") + '">' + who + "</text>";
  }
  function unit(p) { var n = Math.sqrt(p[0] * p[0] + p[1] * p[1]); return [p[0] / n, p[1] / n, 0]; }
  var u1 = unit([A[0] - O[0], A[1] - O[1]]), u2 = unit([B[0] - O[0], B[1] - O[1]]), n1 = [u1[1], -u1[0], 0], n2 = [-u2[1], u2[0], 0];
  // the ways of the two hydrogen atoms and of the oxygen atom at the far end of a swing
  function ways(mode) {
    var a = mode === 3 ? n1 : u1, b = mode === 3 ? n2 : mode === 2 ? [-u2[0], -u2[1], 0] : u2;
    return [a, b, [-(a[0] + b[0]) * RATIO, -(a[1] + b[1]) * RATIO, 0]];
  }
  function moved(p, w, far) { return [p[0] + FAR * far / 100 * w[0], p[1] + FAR * far / 100 * w[1], 0]; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var mode = Math.round(v.mode), w = ways(mode), a = moved(A, w[0], v.far), b = moved(B, w[1], v.far), o = moved(O, w[2], v.far);
      var p = unit([a[0] - o[0], a[1] - o[1]]), q = unit([b[0] - o[0], b[1] - o[1]]);
      return { note: NOTES[mode - 1], angle: Math.acos(p[0] * q[0] + p[1] * q[1]) * 180 / Math.PI, say: Math.abs(v.far) < 5 ? "rest" : ["same", "other", "bend"][mode - 1] };
    },
    draw: function (v, m, t) {
      var mode = Math.round(v.mode), w = ways(mode), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function at(p) { var q = S.view(p, v.turn, v.tilt); return [W / 2 + SCALE * q[0], 100 - SCALE * q[1], q[2]]; }
      var rest = [A, B, O], now = rest.map(function (p, k) { return at(moved(p, w[k], v.far)); }), still = rest.map(at);
      still.forEach(function (p, k) { out += '<circle fill="none" class="grid" stroke-dasharray="3 3" cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="' + (k === 2 ? 24 : 16) + '"/>'; });
      [0, 1].forEach(function (k) { out += line("", now[k][0], now[k][1], now[2][0], now[2][1], ' stroke-width="3" ' + ink("stroke", "#4B5563")); });
      [0, 1, 2].sort(function (a, b) { return now[a][2] - now[b][2]; }).forEach(function (k) { out += ball(now[k][0], now[k][1], k === 2 ? 24 : 16, k === 2 ? "O" : "H"); });
      [0, 1].forEach(function (k) {                                    // the way of each hydrogen atom, beside the molecule
        var p = at(rest[k]), q = at(moved(rest[k], w[k], 100)), dx = q[0] - p[0], dy = q[1] - p[1], n = Math.sqrt(dx * dx + dy * dy), s = k ? 1 : -1;
        if (n > 6) out += arrow(p[0] + s * 44 - dx, p[1] - dy, p[0] + s * 44 + dx, p[1] + dy, PURPLE, 2);
      });
      return out + text("num", W / 2, 212, NOTES[mode - 1] + " cm⁻¹");
    },
  };
})());
