/* P1, chapter 7: the electrons of an atom in their rooms, 1 to 36, in three ways of filling. See figure.yaml. */
chbFigure("fill-the-boxes", (function () {
  var W = 400, H = 300, U = 26;
  var SYM = ("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr").split(" ");
  var NAME = ["1s", "2s", "2p", "3s", "3p", "4s", "3d", "4p", "5s"], ROOMS = [1, 1, 3, 1, 3, 1, 5, 3, 1];
  var X = { s: 46, p: 104, d: 214 }, Y = [272, 238, 204, 170, 136, 102, 74, 40, 8];
  var FILL = { s: "#1D4ED8", p: "#B45309", d: "#0D9488" };

  function rule(z) {                                   // the electrons of each subshell by the rule
    return NAME.map(function (_, i) { var n = Math.min(z, 2 * ROOMS[i]); z -= n; return n; });
  }
  function one(n, rooms) {                             // one electron in each room first
    var out = [], k;
    for (k = 0; k < rooms; k++) out.push((k < n ? 1 : 0) + (k < n - rooms ? 1 : 0));
    return out;
  }
  function two(n, rooms) {                             // a pair in each room first
    var out = [], k;
    for (k = 0; k < rooms; k++) { out.push(Math.max(0, Math.min(2, n))); n -= 2; }
    return out;
  }
  function single(rows) {
    return rows.reduce(function (s, r) { return s + r.filter(function (n) { return n === 1; }).length; }, 0);
  }
  function arrow(x, y, up) {
    var a = up ? 8 : -8;
    return '<line class="axis" x1="' + x + '" y1="' + (y + a) + '" x2="' + x + '" y2="' + (y - a) + '"/><path class="dot" d="M' + x + " " +
      (y - a) + "L" + (x - 2.6) + " " + (y - a + (up ? 5 : -5)) + "L" + (x + 2.6) + " " + (y - a + (up ? 5 : -5)) + 'Z"/>';
  }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var held = rule(v.z), good = held.map(function (n, i) { return one(n, ROOMS[i]); }), rows = good, say = "good", last = 0;
      held.forEach(function (n, i) { if (n) last = i; });
      if (v.way === 1) {
        rows = held.map(function (n, i) { return two(n, ROOMS[i]); });
        say = single(rows) === single(good) ? "same" : "pairs";
      } else if (v.way === 2) {
        held = held.slice(); held[last]--; held[last + 1]++;
        rows = held.map(function (n, i) { return one(n, ROOMS[i]); });
        say = "above"; last++;
      } else if (v.z === 24 || v.z === 29) say = "breaks";
      return { z: v.z, rows: rows, unpaired: single(rows), last: held[last], at: last, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], wrong = m.say === "pairs" || m.say === "above";
      NAME.forEach(function (name, i) {
        var x = X[name[1]], y = Y[i], k, n, bad;
        if (i === 8 && m.at < 8) return;
        out.push(text("num", x - 5, y + 17, name, "end"));
        for (k = 0; k < ROOMS[i]; k++) {
          n = m.rows[i][k]; bad = wrong && i === m.at && n > 0;
          out.push('<rect x="' + (x + U * k) + '" y="' + y + '" width="' + U + '" height="' + U + '" fill="' + FILL[name[1]] + '" fill-opacity="' +
            (n ? 0.2 : 0.05) + '" stroke="' + (bad ? "#BE123C" : FILL[name[1]]) + '" stroke-width="' + (bad ? 2.4 : 1) + '"/>');
          if (n) out.push(arrow(x + U * k + (n === 2 ? 8 : 13), y + 13, true));
          if (n === 2) out.push(arrow(x + U * k + 18, y + 13, false));
        }
      });
      out.push(text("lab", 385, 292, m.z + " " + SYM[m.z - 1], "end"));
      return out.join("");
    },
  };
})());
