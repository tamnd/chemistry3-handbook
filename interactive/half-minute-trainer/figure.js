/* O1, chapter 2: six skeletons to read, and the five answers one at a time as marks on the drawing. The places are those of the
   records in structures/. "bonds" holds the order and, for a double bond, the side of its second line (0: both lines beside the
   middle). The still twin is figs/O1/o1-02-half-minute-trainer.py. */
chbFigure("half-minute-trainer", (function () {
  var W = 440, H = 220, HAND = "#B45309", GIVE = "#0F6868";
  var ALL = [
    { charge: "lose", frame: "flat", hands: [], ring: [4, 5, 6, 7, 8, 9],
      parts: [["acid", "#BE123C", [10, 11, 12]], ["ester", "#B45309", [1, 2, 3]]],
      place: [12], scale: 30, label: ["", "", "O", "O", "", "", "", "", "", "", "", "O", "OH"],
      at:
        [[2.274, -0.878], [1.531, -0.208], [1.74, 0.77], [0.58, -0.516], [-0.163, 0.154], [0.046, 1.132], [-0.696,
        1.802], [-1.647, 1.494], [-1.856, 0.516], [-1.114, -0.154], [-1.323, -1.132], [-0.581, -1.802], [-2.274,
        -1.44]],
      bonds:
        [[0, 1, 1, 0], [1, 2, 2, 0], [1, 3, 1, 0], [3, 4, 1, 0], [4, 5, 2, 1], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 1,
        0], [8, 9, 2, 1], [9, 4, 1, 0], [9, 10, 1, 0], [10, 11, 2, 0], [10, 12, 1, 0]] },
    { charge: "none", frame: "flat", hands: [], ring: [4, 5, 6, 7, 9, 10],
      parts: [["amide", "#7C3AED", [1, 2, 3]], ["alcohol", "#1D4ED8", [8]]],
      place: [], scale: 30, label: ["", "", "O", "NH", "", "", "", "", "OH", "", ""],
      at:
        [[-2.598, -1], [-1.732, -0.5], [-1.732, 0.5], [-0.866, -1], [0, -0.5], [0.866, -1], [1.732, -0.5], [1.732,
        0.5], [2.598, 1], [0.866, 1], [0, 0.5]],
      bonds:
        [[0, 1, 1, 0], [1, 2, 2, 0], [1, 3, 1, 0], [3, 4, 1, 0], [4, 5, 2, 1], [5, 6, 1, 0], [6, 7, 2, 1], [7, 8, 1,
        0], [7, 9, 1, 0], [9, 10, 2, 1], [10, 4, 1, 0]] },
    { charge: "none", frame: "two", hands: [], ring: [1, 2, 3, 4, 5, 6, 8, 10, 12],
      parts: [["amide", "#7C3AED", [6, 7, 8]], ["amide", "#7C3AED", [10, 11, 8, 12]]],
      place: [], scale: 30, label: ["", "N", "", "N", "", "", "", "O", "N", "", "", "O", "N", ""],
      at:
        [[2.361, -0.461], [1.617, 0.208], [1.722, 1.202], [0.808, 1.609], [0.139, 0.866], [0.639, 0], [0.139,
        -0.866], [0.639, -1.732], [-0.861, -0.866], [-1.361, -1.732], [-1.361, 0], [-2.361, 0], [-0.861, 0.866],
        [-1.361, 1.732]],
      bonds:
        [[0, 1, 1, 0], [1, 2, 1, 0], [2, 3, 2, 1], [3, 4, 1, 0], [4, 5, 2, 1], [5, 1, 1, 0], [5, 6, 1, 0], [6, 7, 2,
        0], [6, 8, 1, 0], [8, 9, 1, 0], [8, 10, 1, 0], [10, 11, 2, 0], [10, 12, 1, 0], [12, 4, 1, 0], [12, 13, 1,
        0]] },
    { charge: "none", frame: "bent", hands: [4, 8, 1], ring: [1, 2, 3, 4, 8, 10],
      parts: [["alcohol", "#1D4ED8", [9]]],
      place: [], scale: 30, label: ["", "", "", "", "", "", "", "", "", "OH", ""],
      at:
        [[2.165, -1.5], [1.299, -1], [1.299, 0], [0.433, 0.5], [-0.433, 0], [-1.299, 0.5], [-1.299, 1.5], [-2.165,
        0], [-0.433, -1], [-1.299, -1.5], [0.433, -1.5]],
      bonds:
        [[0, 1, 1, 0], [1, 2, 1, 0], [2, 3, 1, 0], [3, 4, 1, 0], [4, 5, 1, 0], [5, 6, 1, 0], [5, 7, 1, 0], [4, 8, 1,
        0], [8, 9, 1, 0], [8, 10, 1, 0], [10, 1, 1, 0]] },
    { charge: "take", frame: "two", hands: [5], ring: [9, 10, 11, 12, 13, 14, 15, 16, 17, 18],
      parts: [["alcohol", "#1D4ED8", [6]], ["amine", "#4D7C0F", [3]], ["ether", "#475569", [8]]],
      place: [3], scale: 30, label: ["", "", "", "NH", "", "", "OH", "", "O", "", "", "", "", "", "", "", "", "", ""],
      at:
        [[-4.33, 0.25], [-3.464, -0.25], [-3.464, -1.25], [-2.598, 0.25], [-1.732, -0.25], [-0.866, 0.25], [-0.866,
        1.25], [0, -0.25], [0.866, 0.25], [1.732, -0.25], [1.732, -1.25], [2.598, -1.75], [3.464, -1.25], [3.464,
        -0.25], [4.33, 0.25], [4.33, 1.25], [3.464, 1.75], [2.598, 1.25], [2.598, 0.25]],
      bonds:
        [[0, 1, 1, 0], [1, 2, 1, 0], [1, 3, 1, 0], [3, 4, 1, 0], [4, 5, 1, 0], [5, 6, 1, 0], [5, 7, 1, 0], [7, 8, 1,
        0], [8, 9, 1, 0], [9, 10, 2, 1], [10, 11, 1, 0], [11, 12, 2, 1], [12, 13, 1, 0], [13, 14, 2, 1], [14, 15, 1,
        0], [15, 16, 2, 1], [16, 17, 1, 0], [17, 18, 2, 1], [18, 9, 1, 0], [18, 13, 1, 0]] },
    { charge: "lose", frame: "chain", hands: [], ring: [],
      parts: [["acid", "#BE123C", [17, 18, 19]], ["double bond", "#475569", [8, 9]]],
      place: [19], scale: 21, label: ["", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "O", "OH"],
      at:
        [[-6.75, 1.299], [-5.75, 1.299], [-5.25, 0.433], [-4.25, 0.433], [-3.75, -0.433], [-2.749, -0.433], [-2.249,
        -1.299], [-1.25, -1.299], [-0.75, -2.165], [0.25, -2.165], [0.75, -1.299], [1.75, -1.299], [2.25, -0.433],
        [3.25, -0.433], [3.75, 0.433], [4.75, 0.433], [5.25, 1.299], [6.25, 1.299], [6.75, 0.433], [6.75, 2.165]],
      bonds:
        [[0, 1, 1, 0], [1, 2, 1, 0], [2, 3, 1, 0], [3, 4, 1, 0], [4, 5, 1, 0], [5, 6, 1, 0], [6, 7, 1, 0], [7, 8, 1,
        0], [8, 9, 2, 1], [9, 10, 1, 0], [10, 11, 1, 0], [11, 12, 1, 0], [12, 13, 1, 0], [13, 14, 1, 0], [14, 15, 1,
        0], [15, 16, 1, 0], [16, 17, 1, 0], [17, 18, 2, 0], [17, 19, 1, 0]] }
  ];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = ALL[v.pick - 1], n = a.hands.length;
      var say = ["read", "groups", "charge-" + a.charge, "frame-" + a.frame, n ? n > 1 ? "hands" : "hand" : "nohand", "size"][v.look];
      return { open: v.look, groups: a.parts.length, hands: n, size: a.at.length, say: say };
    },
    draw: function (v, m, t) {
      var a = ALL[v.pick - 1], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var P = a.at.map(function (p) { return [W / 2 + a.scale * p[0], 104 - a.scale * p[1]]; });
      function seg(p, q, d, from, to, more) {
        var x = q[0] - p[0], y = q[1] - p[1], n = Math.hypot(x, y), u = [-y / n * d, x / n * d];
        out.push("<line " + more + ' x1="' + t.f2(p[0] + x * from + u[0]) + '" y1="' + t.f2(p[1] + y * from + u[1]) + '" x2="' + t.f2(p[0] + x * to + u[0]) + '" y2="' + t.f2(p[1] + y * to + u[1]) + '"/>');
      }
      if (v.look >= 3) a.bonds.forEach(function (b) {
        var inRing = a.ring.indexOf(b[0]) >= 0 && a.ring.indexOf(b[1]) >= 0;
        if (inRing || a.frame === "chain") seg(P[b[0]], P[b[1]], 0, 0, 1, 'stroke-width="13" stroke-linecap="round" stroke-opacity="0.18" ' + ink("stroke", "#475569"));
      });
      if (v.look >= 1) a.parts.forEach(function (part) {
        part[2].forEach(function (i) { out.push('<circle opacity="0.3" r="13" cx="' + t.f2(P[i][0]) + '" cy="' + t.f2(P[i][1]) + '" ' + ink("fill", part[1]) + "/>"); });
      });
      a.bonds.forEach(function (b) {
        var p = P[b[0]], q = P[b[1]], from = a.label[b[0]] ? 0.25 : 0, to = a.label[b[1]] ? 0.75 : 1;
        if (b[2] === 2 && b[3] === 0) { seg(p, q, 2, from, to, 'class="line"'); seg(p, q, -2, from, to, 'class="line"'); return; }
        seg(p, q, 0, from, to, 'class="line"');
        if (b[2] === 2) seg(p, q, -4.5 * b[3], Math.max(from, 0.12), Math.min(to, 0.88), 'class="line"');
      });
      a.label.forEach(function (s, i) {
        if (!s) return;
        var left = s.length > 1 && P[i][0] < W / 2 && !a.bonds.some(function (b) { return (b[0] === i && P[b[1]][0] < P[i][0] - 3) || (b[1] === i && P[b[0]][0] < P[i][0] - 3); });
        out.push('<text class="lab" style="font-size:13px" text-anchor="' + (left ? "end" : "start") + '" x="' + t.f2(P[i][0] + (left ? 5 : -5)) + '" y="' + t.f2(P[i][1] + 4.6) + '">' + (left ? s.split("").reverse().join("") : s) + "</text>");
      });
      if (v.look >= 2) a.place.forEach(function (i) { out.push('<circle fill="none" stroke-width="2" r="16" cx="' + t.f2(P[i][0]) + '" cy="' + t.f2(P[i][1]) + '" ' + ink("stroke", GIVE) + "/>"); });
      if (v.look >= 4) a.hands.forEach(function (i) { out.push('<circle r="5" cx="' + t.f2(P[i][0]) + '" cy="' + t.f2(P[i][1]) + '" ' + ink("fill", HAND) + "/>"); });
      if (v.look >= 5) P.forEach(function (p, i) {
        // the number stands in the middle of the widest gap between the bonds of this atom
        var g = a.bonds.filter(function (b) { return b[0] === i || b[1] === i; }).map(function (b) {
          var q = P[b[0] === i ? b[1] : b[0]]; return Math.atan2(q[1] - p[1], q[0] - p[0]);
        }).sort(function (x, y) { return x - y; }), wide = 0, w = 0;
        g.forEach(function (x, k) { var d = k + 1 < g.length ? g[k + 1] - x : g[0] + 2 * Math.PI - x; if (d > wide) { wide = d; w = x + d / 2; } });
        var far = a.label[i] ? 21 : i > 8 ? 16 : 13;
        out.push('<text class="num" text-anchor="middle" x="' + t.f2(p[0] + far * Math.cos(w)) + '" y="' + t.f2(p[1] + far * Math.sin(w) + 3.5) + '">' + (i + 1) + "</text>");
      });
      out.push('<text class="lab" style="font-size:15px;font-weight:700" x="12" y="22">' + "ABCDEF".charAt(v.pick - 1) + "</text>");
      return out.join("");
    },
  };
})());
