/* O2, chapter 14: two flat links of a chain, and the two bonds between them that turn. See figure.yaml. */
chbFigure("flat-plate-turn", (function () {
  var S = chbSpace, W = 460, H = 330, SCALE = 40, RAD = Math.PI / 180, TEAL = "#0F6868", BLUE = "#1D4ED8", BROWN = "#B45309", OCHRE = "#A16207", RED = "#BE123C";
  var BONDS = [["CA0", "C0"], ["C0", "O0", 2], ["C0", "N"], ["N", "H"], ["N", "CA"], ["CA", "CB"], ["CA", "C"], ["C", "O", 2], ["C", "N2"], ["N2", "H2"], ["N2", "CA2"]];
  // The pairs of atoms on the two sides of a bond that turns.
  var PAIRS = [["C0", "O"], ["C0", "N2"], ["O0", "C"], ["O0", "CB"], ["O0", "O"], ["O0", "N2"], ["O0", "CA2"], ["O0", "H2"], ["C0", "H2"], ["C0", "CA2"], ["CA0", "O"], ["CA0", "N2"],
    ["CA0", "C"], ["CA0", "CB"], ["CA0", "CA2"], ["CA0", "H2"], ["H", "O"], ["H", "N2"], ["H", "CB"], ["H", "H2"], ["H", "CA2"], ["CB", "CA2"], ["CB", "H2"]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function bar(x1, y1, x2, y2, hex, w, extra) { return line("", x1, y1, x2, y2, ' stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "")); }
  function minus(a, b) { return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]; }
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function unit(a) { var n = Math.sqrt(dot(a, a)); return [a[0] / n, a[1] / n, a[2] / n]; }
  // The atom that stands r from c, with the angle at c and the turn about the bond from b to c.
  function atom(a, b, c, r, angle, turn) {
    var u = unit(minus(c, b)), n = unit(cross(minus(b, a), u)), m = cross(n, u), s = Math.sin(angle * RAD);
    return [0, 1, 2].map(function (i) { return c[i] + r * (-Math.cos(angle * RAD) * u[i] + s * (Math.cos(turn * RAD) * m[i] + Math.sin(turn * RAD) * n[i])); });
  }
  function places(left, right) {
    var h = 55.7 * RAD, g = 54.75 * RAD, p = { CA: [0, 0, 0], N: [-1.458 * Math.sin(h), -1.458 * Math.cos(h), 0], C: [1.524 * Math.sin(h), -1.524 * Math.cos(h), 0],
      CB: [0, 1.53 * Math.cos(g), 1.53 * Math.sin(g)] };
    p.C0 = atom(p.C, p.CA, p.N, 1.328, 121.1, left);
    p.O0 = atom(p.CA, p.N, p.C0, 1.231, 122.8, 0);
    p.CA0 = atom(p.CA, p.N, p.C0, 1.524, 116.5, 180);
    p.H = atom(p.C, p.CA, p.N, 1.01, 119.4, left + 180);
    p.N2 = atom(p.N, p.CA, p.C, 1.328, 116.5, right);
    p.O = atom(p.N, p.CA, p.C, 1.231, 120.8, right + 180);
    p.CA2 = atom(p.CA, p.C, p.N2, 1.458, 121.1, 180);
    p.H2 = atom(p.CA, p.C, p.N2, 1.01, 119.4, 0);
    return p;
  }
  function closest(p) {                                                       // the pair that is closest for its kind
    var best = null;
    PAIRS.forEach(function (k) {
      var d = minus(p[k[0]], p[k[1]]), far = Math.sqrt(dot(d, d)), part = far / (k[0][0] === "H" || k[1][0] === "H" ? 2 : 2.7);
      if (!best || part < best.part) best = { part: part, far: far, pair: k };
    });
    return best;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var p = places(v.left, v.right), a = unit(minus(p.O0, p.C0)), b = unit(minus(p.O, p.C)), angle = Math.acos(Math.max(-1, Math.min(1, dot(a, b)))) / RAD, n = closest(p);
      return { angle: angle, near: 100 * n.far, say: n.part < 1 ? "clash" : angle < 30 ? "same" : angle > 150 ? "far" : "free" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", p = places(v.left, v.right), out = [], near = closest(p), at = {};
      var mid = [0, 1, 2].map(function (i) { return (p.N[i] + p.CA[i] + p.C[i]) / 3; }), o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: SCALE };
      Object.keys(p).forEach(function (k) { at[k] = S.place(minus(p[k], mid), o); });
      function plate(names, hex) {
        var c = [0, 1, 2].map(function (i) { return names.reduce(function (s, k) { return s + p[k][i] / names.length; }, 0); }), z = 0, pts;
        pts = names.map(function (k) {
          var q = k === "CA" ? p[k] : p[k].map(function (x, i) { return c[i] + 1.25 * (x - c[i]); }), e = S.place(minus(q, mid), o);
          z += e.z / names.length;
          return t.f2(e.x) + "," + t.f2(e.y);
        });
        out.push({ z: z - 0.6, svg: '<polygon points="' + pts.join(" ") + '" fill="' + hex + '" fill-opacity="0.2" stroke-width="1" ' + ink("stroke", hex) + "/>" });
      }
      plate(["CA0", "O0", "CA", "H"], TEAL);
      plate(["CA", "O", "CA2", "H2"], BLUE);
      BONDS.forEach(function (b) {
        var d = minus(p[b[1]], p[b[0]]), far = Math.sqrt(dot(d, d));                  // a stick ends at the skin of the two balls
        function on(s) { return S.place(minus(p[b[0]].map(function (x, i) { return x + s * d[i]; }), mid), o); }
        var a = on((b[0][0] === "H" ? 0.2 : 0.28) / far), e = on(1 - (b[1][0] === "H" ? 0.2 : 0.28) / far), dx = e.x - a.x, dy = e.y - a.y, n = Math.hypot(dx, dy) || 1, turns = (b[0] === "N" && b[1] === "CA") || (b[0] === "CA" && b[1] === "C");
        (b[2] ? [-2.4, 2.4] : [0]).forEach(function (s) {
          out.push({ z: (a.z + e.z) / 2, svg: bar(a.x - s * dy / n, a.y + s * dx / n, e.x - s * dy / n, e.y + s * dx / n, turns ? BROWN : "#4B5563", turns ? 4.5 : 2.6) });
        });
      });
      if (near.part < 1) out.push({ z: 50, svg: bar(at[near.pair[0]].x, at[near.pair[0]].y, at[near.pair[1]].x, at[near.pair[1]].y, RED, 2.4, ' stroke-dasharray="4 3"') });
      Object.keys(p).forEach(function (k) {
        var c = k === "CA" ? [BROWN, "#FFFFFF"] : k === "CB" ? [OCHRE, "#FFFFFF"] : S.COLOURS[k[0]], q = at[k], r = SCALE * q.f * (k[0] === "H" ? 0.22 : 0.31), hit = near.part < 1 && near.pair.indexOf(k) >= 0;
        out.push({ z: q.z, svg: '<circle class="atom" cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(r) + '" fill="' + c[0] + '"' + (hit ? ' style="stroke:' + RED + ';stroke-width:2.6"' : "") + "/>" +
          (k[0] === "H" ? "" : '<text class="symbol" x="' + t.f2(q.x) + '" y="' + t.f2(q.y + 0.4 * r) + '" font-size="' + t.f2(1.15 * r) + '" fill="' + c[1] + '" text-anchor="middle">' + k[0] + "</text>") });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) +
        '<rect x="12" y="11" width="11" height="11" fill-opacity="0.3" fill="' + TEAL + '" ' + ink("stroke", TEAL) + "/>" + text("lab", 28, 21, vi ? "tấm 1" : "plate 1", "start") +
        '<rect x="437" y="11" width="11" height="11" fill-opacity="0.3" fill="' + BLUE + '" ' + ink("stroke", BLUE) + "/>" + text("lab", 432, 21, vi ? "tấm 2" : "plate 2", "end") +
        '<circle cx="18" cy="' + (H - 16) + '" r="6" fill="' + OCHRE + '"/>' + text("lab", 28, H - 12, vi ? "mạch bên" : "side chain", "start") +
        bar(W - 26, H - 16, W - 12, H - 16, BROWN, 4.5) + text("lab", W - 32, H - 12, vi ? "liên kết xoay được" : "a bond that turns", "end");
    },
  };
})());
