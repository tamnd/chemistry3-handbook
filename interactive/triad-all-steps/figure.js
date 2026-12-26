/* B1, chapter 7: the four acts of a catalytic triad in nine steps, and the place of each step on the profile. See figure.yaml. */
chbFigure("triad-all-steps", (function () {
  var W = 420, H = 348, CM = 40, UP = 204, CUT = 0.17, TOP = 4.35;
  var POLAR = "#4D7C0F", PROTEIN = "#0F6868", MINUS = "#BE123C", PLUS = "#1D4ED8", GREY = "#6B7280", STAR = "#B45309", ARROW = "#0F6868", INK = "";
  // places in cm from the lower left corner of the pocket, as in figs/B1/_b1_07.py
  var AT = { C: [1.45, 2.75], O: [1.45, 3.62], R: [0.5, 2.3], N: [1.45, 1.8], OS: [2.45, 2.75], HS: [2.95, 2.52], OW: [2.3, 1.6], HW: [2.85, 1.85], HW2: [2.3, 1.05],
    NE: [3.62, 2.24], CE: [4.12, 1.88], ND: [4.62, 2.24], CG: [4.43, 2.82], CD: [3.81, 2.82], HN: [3.12, 2.08], HD: [5.1, 2.08], OA: [5.68, 1.88], CA: [6.05, 2.36], OB: [6.42, 1.88] };
  // the state of the pocket in each step, and the numbers of the steps with arrows
  var STATE = ["S0", "S0", "S1", "S1", "S2", "S3", "S4", "S4", "S5"], MOVES = { 2: 1, 4: 2, 6: 3, 8: 4 };
  // the profile: along the way and height, as drawn. One station for each step
  var STATIONS = [[0.7, 0], [2.2, 54], [2.95, 40], [3.7, 50], [5.7, -28], [7.7, 48], [8.45, 38], [9.2, 46], [11.0, -30]];
  var SAY = ["in-the-pocket", "act-one", "first-stop", "act-two", "piece-on-serine", "act-three", "second-stop", "act-four", "as-before"];

  function ink(kind, hex) { return kind + ":" + (hex ? "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))" : "var(--ink, #1a1a1a)"); }
  function far(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1]); }
  function go(p, q, d) { var s = d / far(p, q); return [p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])]; }
  function mid(p, q, s) { return [p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])]; }
  function by(p, x, y) { return [p[0] + x, p[1] + y]; }
  function f(x) { return Number(x).toFixed(2); }
  function xy(p) { return f(CM * p[0]) + "," + f(UP - CM * p[1]); }

  function line(p, q, hex, width, dots) {
    return '<polyline points="' + xy(p) + " " + xy(q) + '" style="fill:none;stroke-linecap:round;stroke-width:' + (width || 1.7) + ";" + ink("stroke", hex) + (dots ? ";stroke-dasharray:0.1 4" : "") + '"/>';
  }
  function dotted(p, q, a, b, hex) { return line(go(p, q, a), go(q, p, b), hex || GREY, 2, true); }
  // a bond with a piece cut off at each end. side 1 or -1 puts the second line of a double bond to the left or to the right of the way
  function bond(p, q, hex, cutP, cutQ, order, side) {
    var u = [(q[0] - p[0]) / far(p, q), (q[1] - p[1]) / far(p, q)], n = [-u[1], u[0]];
    var a = by(p, cutP * u[0], cutP * u[1]), b = by(q, -cutQ * u[0], -cutQ * u[1]), k = 0.1 * side, e = 0.1;
    if (order !== 2) return line(a, b, hex);
    if (!side) return line(by(a, 0.05 * n[0], 0.05 * n[1]), by(b, 0.05 * n[0], 0.05 * n[1]), hex) + line(by(a, -0.05 * n[0], -0.05 * n[1]), by(b, -0.05 * n[0], -0.05 * n[1]), hex);
    return line(a, b, hex) + line(by(a, k * n[0] + (cutP ? 0 : e * u[0]), k * n[1] + (cutP ? 0 : e * u[1])), by(b, k * n[0] - (cutQ ? 0 : e * u[0]), k * n[1] - (cutQ ? 0 : e * u[1])), hex);
  }
  function letter(p, text, hex, how) {
    return '<text class="symbol" text-anchor="' + (how || "middle") + '" x="' + f(CM * p[0]) + '" y="' + f(UP - CM * p[1] + 4.3) + '" style="font-size:12.5px;' + ink("fill", hex) + '">' + text + "</text>";
  }
  function pair(p, angle, hex) {
    var a = angle * Math.PI / 180, m = by(p, 0.22 * Math.cos(a), 0.22 * Math.sin(a));
    return [-1, 1].map(function (s) {
      return '<circle cx="' + f(CM * (m[0] - 0.05 * s * Math.sin(a))) + '" cy="' + f(UP - CM * (m[1] + 0.05 * s * Math.cos(a))) + '" r="1.25" style="' + ink("fill", hex) + '"/>';
    }).join("");
  }
  function star(p) {
    var i, a, r, out = [];
    for (i = 0; i < 10; i++) { a = (90 + 36 * i) * Math.PI / 180; r = i % 2 ? 0.06 : 0.14; out.push(xy(by(p, r * Math.cos(a), r * Math.sin(a)))); }
    return '<polygon points="' + out.join(" ") + '" style="' + ink("fill", STAR) + '"/>';
  }
  // a curved arrow from p to q, high above the straight line by h, with a piece cut off at each end
  function bend(p, q, h, start, stop, hex) {
    var d = [q[0] - p[0], q[1] - p[1]], l = far(p, q), m = by(mid(p, q, 0.5), -2 * h * d[1] / l, 2 * h * d[0] / l), pts = [], keep = [], i, s, total = 0, run = 0, a, b, u;
    for (i = 0; i <= 80; i++) { s = i / 80; pts.push([(1 - s) * (1 - s) * p[0] + 2 * s * (1 - s) * m[0] + s * s * q[0], (1 - s) * (1 - s) * p[1] + 2 * s * (1 - s) * m[1] + s * s * q[1]]); }
    for (i = 1; i <= 80; i++) total += far(pts[i], pts[i - 1]);
    pts.forEach(function (x, k) { if (k) run += far(x, pts[k - 1]); if (run >= start && run <= total - stop) keep.push(x); });
    b = keep[keep.length - 1];
    keep = keep.filter(function (x) { return far(x, b) > 0.13; });
    a = keep[keep.length - 1];
    u = [(b[0] - a[0]) / far(a, b), (b[1] - a[1]) / far(a, b)];
    return '<polyline points="' + keep.map(xy).join(" ") + '" style="fill:none;stroke-width:1.9;' + ink("stroke", hex) + '"/>' +
      '<polygon points="' + xy(b) + " " + xy(by(b, -0.19 * u[0] - 0.08 * u[1], -0.19 * u[1] + 0.08 * u[0])) + " " + xy(by(b, -0.19 * u[0] + 0.08 * u[1], -0.19 * u[1] - 0.08 * u[0])) + '" style="' + ink("fill", hex) + '"/>';
  }

  // the arrows that lead out of a state
  function arrows(state) {
    var p = AT, c = p.C, o = p.O, s = p.OS, n = p.NE, w = p.OW, out;
    if (state === "S0") out = [[mid(c, o, 0.55), by(o, -0.08, 0), 0.34, 0.06, 0.14], [by(s, -0.22, 0), c, 0.2, 0, 0.07], [mid(s, p.HS, 0.6), s, -0.3, 0.05, 0.16], [by(n, -0.2, -0.07), p.HS, 0.26, 0.02, 0.16]];
    else if (state === "S3") out = [[mid(c, o, 0.55), by(o, -0.08, 0), 0.34, 0.06, 0.14], [by(w, -0.13, 0.18), c, -0.16, 0, 0.1], [mid(w, p.HW, 0.65), by(w, 0.12, -0.16), 0.2, 0.04, 0], [by(n, -0.2, -0.07), p.HW, 0.24, 0.02, 0.16]];
    else {
      out = [[by(o, -0.24, 0), by(c, -0.09, 0.45), -0.32, 0.02, 0]];
      if (state === "S1") out.push([mid(c, p.N, 0.45), by(p.N, 0.1, 0.18), 0.3, 0.04, 0], [by(p.N, 0.23, 0), p.HN, 0.2, 0.02, 0.16]);
      else out.push([mid(c, s, 0.55), s, 0.3, 0.04, 0.17], [by(s, 0.07, -0.2), p.HN, -0.2, 0.02, 0.16]);
      out.push([mid(n, p.HN, 0.55), n, -0.32, 0.03, 0.17]);
    }
    return out.map(function (a) { return bend(a[0], a[1], a[2], a[3], a[4], ARROW); }).join("");
  }

  function pocket(state) {
    var p = AT, full = state === "S1" || state === "S4", his = full ? PLUS : POLAR, out = [], ring = ["NE", "CE", "ND", "CG", "CD"], middle = [4.12, 2.4], m, o;
    out.push('<rect x="12" y="' + f(UP - CM * (TOP + 0.6)) + '" width="252" height="24" style="' + ink("fill", PROTEIN) + ';fill-opacity:0.16"/>');
    [[2.72, "Ser 195"], [4.45, "His 57"], [5.95, "Asp 102"]].forEach(function (a) {
      out.push('<text class="lab" text-anchor="middle" x="' + f(CM * a[0]) + '" y="' + f(UP - CM * (TOP + 0.3) + 4) + '" style="stroke:none">' + a[1] + "</text>");
    });
    // two N-H of the backbone over the oxygen
    [-1, 1].forEach(function (s) {
      var n = [p.O[0] + 0.55 * s, TOP + 0.28], h = [p.O[0] + 0.4 * s, TOP - 0.18];
      out.push(letter(n, "N", PROTEIN), letter(h, "H", PROTEIN), bond(n, h, PROTEIN, 0.15, 0.13));
      if (state !== "S5") out.push(dotted(h, p.O, 0.17, 0.2, PROTEIN));
    });
    // aspartate
    out.push(line(p.CA, [p.CA[0], TOP], MINUS), bond(p.CA, p.OA, MINUS, 0, CUT), bond(p.CA, p.OB, MINUS, 0, CUT, 2, 0), letter(p.OA, "O", MINUS), letter(by(p.OA, -0.04, -0.3), "−", MINUS), letter(p.OB, "O", MINUS));
    // histidine
    ring.forEach(function (a, i) {
      var b = ring[(i + 1) % 5], two = a + b === "CGCD" || a + b === "NECE", u = [p[b][0] - p[a][0], p[b][1] - p[a][1]], v = [middle[0] - p[a][0], middle[1] - p[a][1]];
      out.push(bond(p[a], p[b], his, a.charAt(0) === "N" ? CUT : 0, b.charAt(0) === "N" ? CUT : 0, two ? 2 : 1, u[0] * v[1] - u[1] * v[0] > 0 ? 1 : -1));
    });
    out.push(letter(p.NE, "N", his), letter(p.ND, "N", his), letter(p.HD, "H", his), bond(p.ND, p.HD, his, CUT, 0.14), dotted(p.HD, p.OA, 0.17, 0.2));
    out.push(line(p.CG, by(p.CG, 0.22, 0.45), his), line(by(p.CG, 0.22, 0.45), [p.CG[0] + 0.22, TOP], his));
    if (full) out.push(letter(p.HN, "H", his), bond(p.NE, p.HN, his, CUT, 0.14), letter(middle, "+", his));
    else out.push(pair(p.NE, 198, his));
    // serine
    out.push(line(go(p.OS, [p.OS[0] + 0.25, TOP - 0.6], CUT), [p.OS[0] + 0.25, TOP - 0.6], POLAR), line([p.OS[0] + 0.25, TOP - 0.6], [p.OS[0] + 0.25, TOP], POLAR), letter(p.OS, "O", POLAR));
    if (state === "S0" || state === "S5") out.push(letter(p.HS, "H", POLAR), bond(p.OS, p.HS, POLAR, CUT, 0.14), dotted(p.HS, p.NE, 0.17, 0.28), pair(p.OS, 180, POLAR));
    else out.push(bond(p.C, p.OS, INK, 0, CUT), pair(p.OS, -70, POLAR));
    // the substrate
    if (state === "S5") {
      m = [1.25, 1.9];
      o = by(m, 0.7, -0.4);
      out.push(letter(by(m, -0.75, -0.4), "R"), bond(m, by(m, -0.75, -0.4), INK, 0, 0.16), letter(by(m, 0, 0.8), "O"), bond(m, by(m, 0, 0.8), INK, 0, CUT, 2, 0), letter(o, "O", MINUS), letter(by(o, 0.21, 0.14), "−", MINUS), star(by(o, 0.14, -0.26)), bond(m, o, INK, 0, CUT));
      out.push(bend(by(m, -0.1, -0.4), by(m, -0.5, -1.0), 0.08, 0, 0, GREY));
    } else {
      out.push(letter(p.R, "R"), bond(p.C, p.R, INK, 0, 0.16), letter(p.O, "O", full ? MINUS : INK), bond(p.C, p.O, INK, 0, CUT, full ? 1 : 2, 0));
      if (full) out.push(letter(by(p.O, 0.25, 0.1), "−", MINUS), pair(p.O, 180, MINUS));
    }
    if (state === "S0" || state === "S1") out.push(bond(p.C, p.N, INK, 0, CUT), letter(p.N, "N"), letter(by(p.N, -0.21, 0), "H"), bond(p.N, by(p.N, 0.1, -0.72), INK, CUT, 0.17), letter(by(p.N, 0.13, -0.75), "R'"), pair(p.N, 0));
    if (state === "S1") out.push(dotted(p.HN, p.N, 0.17, 0.32));
    if (state === "S2") {
      m = [1.35, 1.1];
      out.push(letter(m, "N"), letter(by(m, -0.13, 0), 'H<tspan dy="2.5" style="font-size:8px">2</tspan>', INK, "end"), bond(m, by(m, 0.6, 0), INK, 0.15, 0.15), letter(by(m, 0.62, 0), "R'"), bend(by(m, 0.95, -0.02), by(m, 1.8, -0.2), 0.1, 0, 0, GREY));
    }
    if (state === "S3") out.push(letter(p.OW, "O"), star(by(p.OW, -0.29, -0.12)), letter(p.HW, "H"), letter(p.HW2, "H"), bond(p.OW, p.HW, INK, CUT, 0.14), bond(p.OW, p.HW2, INK, CUT, 0.14), pair(p.OW, 120), dotted(p.HW, p.NE, 0.17, 0.28));
    if (state === "S4") out.push(letter(p.N, "O"), star(by(p.N, 0.27, -0.12)), letter(by(p.N, -0.45, -0.22), "H"), bond(p.C, p.N, INK, 0, CUT), bond(p.N, by(p.N, -0.45, -0.22), INK, CUT, 0.14), dotted(p.HN, p.OS, 0.17, 0.32));
    return out.join("");
  }

  function on(s) { return [16 + 34 * s[0], 286 - 0.62 * s[1]]; }
  function profile() {
    var out = [], i, k, a, b;
    out.push("4.00," + f(on(STATIONS[0])[1]));
    for (i = 1; i < STATIONS.length; i++) {
      a = on(STATIONS[i - 1]);
      b = on(STATIONS[i]);
      for (k = 0; k <= 20; k++) out.push(f(a[0] + (b[0] - a[0]) * k / 20) + "," + f(a[1] + (b[1] - a[1]) * (1 - Math.cos(Math.PI * k / 20)) / 2));
    }
    out.push("416.00," + f(on(STATIONS[8])[1]));
    return out.join(" ");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var full = STATE[v.step - 1] === "S1" || STATE[v.step - 1] === "S4";
      return { oxygen: full ? -1 : 0, histidine: full ? 1 : 0, say: SAY[v.step - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", state = STATE[v.step - 1], act = MOVES[v.step] || 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', pocket(state)], p = on(STATIONS[v.step - 1]);
      var acts = vi ? ["1 serine tấn công", "2 mảnh thứ nhất rời đi", "3 nước tấn công", "4 mảnh thứ hai rời đi"] : ["1 serine attacks", "2 the first piece leaves", "3 water attacks", "4 the second piece leaves"];
      function word(x, y, text, how, look) { return '<text class="lab" text-anchor="' + (how || "middle") + '" x="' + f(x) + '" y="' + f(y) + '"' + (look ? ' style="' + look + '"' : "") + ">" + text + "</text>"; }
      if (act) out.push(arrows(state));
      acts.forEach(function (a, i) {
        var y = 58 + 28 * i, now = act === i + 1, done = v.step > 2 * (i + 1);
        if (now) out.push('<rect x="269" y="' + (y - 14) + '" width="147" height="21" rx="3" style="' + ink("fill", ARROW) + ';fill-opacity:0.18"/>');
        out.push(word(274, y, a, "start", (now ? "stroke:none" : done ? "" : "fill-opacity:0.62")));
      });
      out.push('<polyline points="' + profile() + '" style="fill:none;stroke-width:2.2;' + ink("stroke", PROTEIN) + '"/>');
      [1, 3, 5, 7].forEach(function (k, i) { var q = on(STATIONS[k]); out.push(word(q[0] + (i % 2 ? 9 : -9), q[1] - 7, String(i + 1))); });
      out.push(word(4, 303, vi ? "chuỗi" : "chain", "start"), word(4, 316, vi ? "trong túi" : "in the pocket", "start"));
      out.push(word(on(STATIONS[4])[0], 322, vi ? "một mảnh gắn vào serine" : "a piece on the serine"), word(416, 322, vi ? "liên kết đã mở" : "link open", "end"));
      out.push(word(4, 226, vi ? "năng lượng" : "energy", "start"), word(W / 2, 342, vi ? "các bước của phản ứng" : "way of the reaction"));
      out.push('<circle cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="6" style="stroke-width:1.5;stroke:var(--paper, #fff);' + ink("fill", STAR) + '"/>');
      return out.join("");
    }
  };
})());
