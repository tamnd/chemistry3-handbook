/* S13, chapter 7: the house of an atom with 1 to 36 electrons, and the signs for it. See figure.yaml. */
chbFigure("fill-to-krypton", (function () {
  var W = 400, H = 300, U = 24;
  var SYM = ("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr").split(" ");
  var LIST = ["1s", "2s", "2p", "3s", "3p", "4s", "3d", "4p"], WRITE = [0, 1, 2, 3, 4, 6, 5, 7];
  var ROOMS = { s: 1, p: 3, d: 5 }, X = { s: 60, p: 122, d: 232 }, INK = { s: "#1D4ED8", p: "#4D7C0F", d: "#A16207" };
  var CORE = { 2: 1, 10: 3, 18: 5 };                   // a noble gas and how many places of the list it fills

  function hold(z) {                                   // the electrons of each subshell
    var out = LIST.map(function (name) { var n = Math.min(z, 2 * ROOMS[name[1]]); z -= n; return n; });
    return out;
  }
  function boxes(n, rooms) {                           // one in each room first
    var out = [], k;
    for (k = 0; k < rooms; k++) out.push((k < n ? 1 : 0) + (k < n - rooms ? 1 : 0));
    return out;
  }
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '"' + (more || "") + ">" + s + "</text>";
  }
  function arrow(x, y, up) {
    var a = up ? 7 : -7;
    return '<line class="axis" x1="' + x + '" y1="' + (y + a) + '" x2="' + x + '" y2="' + (y - a) + '"/><path class="dot" d="M' + x + " " +
      (y - a) + "L" + (x - 2.5) + " " + (y - a + (up ? 5 : -5)) + "L" + (x + 2.5) + " " + (y - a + (up ? 5 : -5)) + 'Z"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var held = hold(v.z), say = "list", last = 0, top = 0, outer = 0, unpaired = 0;
      held.forEach(function (n, i) { if (n) last = i; });
      if (held[last] === 2 * ROOMS[LIST[last][1]]) say = "full";
      if (v.z === 24 || v.z === 29) { held[5]--; held[6]++; say = v.z === 24 ? "chromium" : "copper"; }
      held.forEach(function (n, i) { if (n) top = Math.max(top, +LIST[i][0]); });
      held.forEach(function (n, i) {
        if (+LIST[i][0] === top) outer += n;
        unpaired += boxes(n, ROOMS[LIST[i][1]]).filter(function (k) { return k === 1; }).length;
      });
      return { z: v.z, held: held, last: last, outer: outer, unpaired: unpaired, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], core = "", from = 0, signs = "";
      LIST.forEach(function (name, i) {
        var kind = name[1], x = X[kind], y = 226 - 29 * i;
        out.push(text("num", x - 6, y + 16, name, "end"));
        boxes(m.held[i], ROOMS[kind]).forEach(function (n, k) {
          var u = x + U * k;
          out.push('<rect x="' + u + '" y="' + y + '" width="' + U + '" height="' + U + '" fill="' + INK[kind] + '" fill-opacity="' + (n ? 0.2 : 0.04) +
            '" stroke="' + INK[kind] + '" stroke-width="' + (i === m.last ? 2 : 0.8) + '"/>');
          if (n) out.push(arrow(u + (n === 2 ? 7.5 : 12), y + 12, true));
          if (n === 2) out.push(arrow(u + 16.5, y + 12, false));
        });
      });
      [2, 10, 18].forEach(function (n) { if (m.z > n) { core = "[" + SYM[n - 1] + "] "; from = CORE[n]; } });
      WRITE.forEach(function (i) {
        if (i < from || !m.held[i]) return;
        signs += LIST[i] + '<tspan dy="-6" font-size="12">' + m.held[i] + '</tspan><tspan dy="6"> </tspan>';
      });
      out.push(text("lab", 60, 285, core + signs, "start", ' xml:space="preserve" style="font-size:17px"'));
      out.push(text("lab", 385, 200, SYM[m.z - 1], "end", ' style="font-size:34px"'), text("num", 385, 222, String(m.z), "end"));
      return out.join("");
    },
  };
})());
