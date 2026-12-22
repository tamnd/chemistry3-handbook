/* P1, chapter 3: a box of CO and O2 before and after the reaction, and the table of the change. The molecules stand on
   fixed places in rows, those that react first. The atoms have the colours of the figures of the books. */
chbFigure("box-to-equation", (function () {
  var W = 420, H = 300, BOX = 186, TALL = 140, TOP = 22, GAP = 28, R = 9;
  var ATOM = { C: "#43474D", O: "#C30503" }, SHAPE = { CO: "CO", O2: "OO", CO2: "OCO" };
  var COLS = [230, 300, 370];

  function molecule(kind, x, y) {                              // the atoms in a row, with a dot on each oxygen
    var s = SHAPE[kind], step = 1.35 * R, first = x - step * (s.length - 1) / 2, order = s === "OCO" ? [0, 2, 1] : [0, 1];
    return order.map(function (i) {
      var cx = (first + step * i).toFixed(1), out = '<circle cx="' + cx + '" cy="' + y + '" r="' + R + '" fill="' + ATOM[s[i]] + '" stroke="#ffffff" stroke-width="0.8"/>';
      return out + (s[i] === "O" ? '<circle cx="' + cx + '" cy="' + y + '" r="2" fill="#ffffff"/>' : "");
    }).join("");
  }
  function box(x0, name, counts) {                             // three columns, one kind after the other
    var out = ['<rect fill="none" class="axis" x="' + x0 + '" y="' + TOP + '" width="' + BOX + '" height="' + TALL + '"/>'], k = 0;
    out.push('<text class="lab" x="' + (x0 + BOX / 2) + '" y="15" text-anchor="middle">' + name + "</text>");
    ["CO", "CO2", "O2"].forEach(function (s) {
      for (var i = 0; i < (counts[s] || 0); i += 1, k += 1) out.push(molecule(s, x0 + 34 + 59 * (k % 3), TOP + 16 + 27 * Math.floor(k / 3)));
    });
    return out.join("");
  }
  function sign(n, plus) { return n < 0 ? "−" + -n : (plus && n > 0 ? "+" : "") + n; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var runs = Math.min(Math.floor(v.co / 2), v.o2), co = v.co - 2 * runs, o2 = v.o2 - runs;
      return { runs: runs, left: co + o2, co: co, o2: o2, say: runs === 0 ? "none" : co + o2 === 0 ? "even" : co && o2 ? "one" : co ? "co" : "o2" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(box(8, vi ? "trước" : "before", { CO: v.co, O2: v.o2 }), box(8 + BOX + GAP, vi ? "sau" : "after", { CO: m.co, CO2: 2 * m.runs, O2: m.o2 }));
      out.push('<path fill="none" class="axis" d="M198 92 h16 m-6 -5 l6 5 l-6 5"/>');
      ["CO", "O₂", "CO₂"].forEach(function (s, i) { out.push('<text class="lab" x="' + COLS[i] + '" y="186" text-anchor="middle">' + s + "</text>"); });
      out.push('<line class="axis" x1="8" y1="193" x2="408" y2="193"/>');
      var last = m.runs ? [-2, -1, 2] : ["", "", ""], change = [-2 * m.runs, -m.runs, 2 * m.runs];
      [[vi ? "trước" : "before", [v.co, v.o2, 0], false], [vi ? "sau" : "after", [m.co, m.o2, 2 * m.runs], false],
        [vi ? "thay đổi" : "change", change, true], [(vi ? "thay đổi, chia cho " : "change, divided by ") + (m.runs || 1), last, true]].forEach(function (r, j) {
        var y = 212 + 24 * j;
        if (j === 3) out.push('<rect x="8" y="' + (y - 16) + '" width="400" height="23" fill="#0F6868" fill-opacity="0.16"/>');
        out.push('<text class="lab" x="14" y="' + y + '">' + r[0] + "</text>");
        r[1].forEach(function (n, i) { out.push('<text class="lab" x="' + COLS[i] + '" y="' + y + '" text-anchor="middle">' + (n === "" ? "" : sign(n, r[2])) + "</text>"); });
      });
      return out.join("");
    },
  };
})());
