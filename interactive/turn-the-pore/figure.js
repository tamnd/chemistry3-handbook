/* B3, chapter 13: the pore CsgG in angstroms, from the entry 4UV3 of the Protein Data Bank. One chain, turned nine times by 40 degrees.
   Same numbers as figs/B3/_b3_13_pore.py, which tells how they were made. The still twin is figs/B3/b3-13-turn-the-pore.py. */
chbFigure("turn-the-pore", (function () {
  var S = chbSpace, W = 440, H = 350, INKS = ["#0F6868", "#5AA3A3", "#7C6BB0"], HOLE = "#C2410C";
  function read(text) { return text.split(" ").map(function (w) { return w.split(",").map(Number); }); }
  var CHAIN = [
    "17.8,-19.7,-31.6 18.3,-16.1,-29.9 23.4,-14.8,-26.9 28.6,-14.4,-23.7 32.6,-13.6,-20.1 34.7,-8.4,-17.6 36,-5.2,-12.7 36.8,-6,-7.3 40.5,-7,-2.1 " +
    "41.8,-4.7,0.5 44.3,-2.7,-0.2 45.2,0.3,0.4 48,2.3,-0.2 50.3,6.6,2 50.4,12.8,2.5 48,16.3,1.3 41.6,16.5,1 35.2,16,1.3 29,13.4,1.4 25,9.5,2.6 " +
    "22.5,3.7,4.5 20.2,-0.4,7.3 17.5,-4.3,8 15.8,-9,4.3 13.8,-14.7,2.3 12.4,-16.5,-0.8 11.3,-12,-1.8 11.7,-8.3,-0.9 17,-7.5,0.5 21.4,-5.8,0.9 " +
    "23,-0.7,-1.7 26.4,3,-0.8 29.2,4.5,-2 32.3,5,-1.2 35.1,5.7,-2.4 38,6.6,-1.6 41.1,6.3,-2.7 43.9,8.4,-0.6 41.3,12.5,-0.6 36,14.7,-3.1 " +
    "30,15.8,-4 25.2,14,-4.6 22.7,16.7,-6.7 22.3,18.5,-9.6 22.9,21.4,-10.9 23.1,23,-13.7 22.8,25.8,-15.1 23.9,27.6,-17.4 23.3,30.2,-19 " +
    "25,32.4,-20.9 25.8,36.3,-22.1 27.9,34.6,-25.9 31.5,31.3,-27.1 34.4,28.5,-26.6 32.4,27.3,-22.8 32.7,28.2,-16.5 32.4,28.6,-10 32.5,25.6,-5.4 " +
    "34.1,22.3,-0.7 35.2,19.4,4.9 33,14.7,6.6 29.4,9.3,7.4 25.9,3.2,7.9 24.1,-2,9.8 22.7,-7.8,10.2 22.4,-14.3,9.7 24.9,-17.9,11.5 26.6,-23.1,11 " +
    "27.8,-29.9,8.8 28.4,-36.3,6.3 27.7,-42.8,3.8 27.1,-45.2,1.4",
    "27.7,-45.8,-0.2 28.7,-40.7,-0.5 29,-33.9,2 28.2,-27.5,4.5 27.4,-21,6.7 27,-14.2,8.4 27.7,-7.5,9.3 29,-0.7,10 31,5.6,10.5 32.7,11.9,11 " +
    "32.5,18.2,10.8 32,22.5,11.9 30.9,19.9,15.3 33.2,15.2,15.8 35,10.3,14.9 33.4,3.6,14.1 32.7,-2.7,11.9 32,-8.9,8.9 30.6,-14.4,5.5 " +
    "29.4,-20.2,2.6 28.8,-26.6,0.1 29,-32.9,-2.4 28,-39.4,-4.9 25.8,-45.6,-6.6 24.7,-46.9,-8.5",
    "24.4,-46.3,-9.8 25.5,-40.3,-9.7 27.4,-34,-7.8 28,-27.6,-5.4 28.5,-21.2,-2.9 29.2,-14.9,-1.7 28.1,-9.4,-1.6 30.5,-7.4,-0.9 31.5,-5.2,1.3 " +
    "34.2,-3.7,2.3 35.1,-1.1,4 37.5,0.2,5.7 38.8,2.9,6.9 40.6,4.2,9.2 42.3,6.8,9.9 43.4,8.2,12.4 45.4,10.5,13.5 45.7,12.6,15.8 45.1,15.4,12 " +
    "49.2,13.8,8.3 54.5,12.1,5.5 58,9.9,7.8 57,6.7,8.9 54.9,3.3,9.9 52.4,-0.8,7.6 49.9,-0.2,9.7 48.2,-1.9,11.9 46.4,-1.5,14.3 44.3,-2.9,16.4 " +
    "42.9,-2.6,16.5"
  ].map(read);
  var SIDES = [
    ["11.7,-17.2,1.3 10.5,-18.1,1.8 9.8,-18.7,0.7 8.7,-18.1,0.1 10.1,-20,0.3 8.1,-18.6,-1 9.4,-20.6,-0.8 8.4,-19.9,-1.4 7.7,-20.4,-2.5", [[0, 1], [1, 2], [2, 3], [2, 4], [3, 5], [4, 6], [5, 7], [6, 7], [7, 8]]],
    ["9.5,-10,0 8,-9.7,0.1 7.6,-9.4,1.5 8.3,-9.7,2.5 6.4,-8.7,1.6", [[0, 1], [1, 2], [2, 3], [2, 4]]],
    ["11.1,-6.8,-1.1 10.5,-6,-2.2 9,-5.8,-2.1 8.4,-5.2,-1 8.2,-6.4,-3 7.1,-5.1,-0.9 6.8,-6.2,-3 6.3,-5.6,-1.9", [[0, 1], [1, 2], [2, 3], [2, 4], [3, 5], [4, 6], [5, 7], [6, 7]]]
  ].map(function (s) { return [read(s[0]), s[1]]; });
  var VIEWS = [{ up: -7.5, scale: 2.55 }, { up: -7.5, scale: 2.55 }, { up: -13, scale: 9 }];
  function turned(p, k) {
    var a = 40 * k * Math.PI / 180;
    return [p[0] * Math.cos(a) - p[2] * Math.sin(a), p[1], p[0] * Math.sin(a) + p[2] * Math.cos(a)];
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var along = 90 - Math.abs(v.tilt);
      return { along: along, say: along <= 25 ? "through" : v.show === 1 ? "open" : v.show === 2 ? "hole" : "side" };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, vi = t.lang === "vi", view = VIEWS[v.show], all = [], k;
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 180, scale: view.scale };
      function at(p) { return S.place([p[0], p[1] - view.up, p[2]], o, true); }
      function piece(pts, ink, wide, edge) {
        var q = pts.map(at), d = "M" + q.map(function (a) { return f2(a.x) + " " + f2(a.y); }).join("L");
        var z = q.reduce(function (s, a) { return s + a.z; }, 0) / q.length;
        all.push({ z: z, svg: '<path fill="none" stroke="#FFFFFF" stroke-linejoin="round" stroke-width="' + (wide + edge) + '" d="' + d + '"/><path fill="none" stroke="' + ink +
          '" stroke-linecap="round" stroke-linejoin="round" stroke-width="' + wide + '" d="' + d + '"/>' });
      }
      function copy(k) {
        if (v.show !== 2) CHAIN.forEach(function (row) {
          var q = row.map(function (p) { return turned(p, k); });
          for (var i = 0; i < q.length - 1; i += 2) piece(q.slice(i, i + 3), INKS[k % 3], 2.6, 2);
        });
        SIDES.forEach(function (s) {
          var q = s[0].map(function (p) { return turned(p, k); });
          s[1].forEach(function (b) { piece([q[b[0]], q[b[1]]], v.show === 2 ? [HOLE, "#1E3A8A", "#0F6868"][SIDES.indexOf(s)] : HOLE, v.show === 2 ? 4.5 : 1.8, 1); });
        });
      }
      for (k = 0; k < 9; k++) if (v.show !== 1 || k === 0 || k > 4) copy(k);
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      var rows = v.show === 2 ? [[HOLE, "Tyr 51"], ["#1E3A8A", "Asn 55"], ["#0F6868", "Phe 56"]] : [[HOLE, vi ? "nhánh bên quanh lỗ hẹp" : "side chains around the hole"]];
      rows.forEach(function (e, i) {
        out += '<circle cx="18" cy="' + (20 + 21 * i) + '" r="6" fill="' + e[0] + '"/><text class="lab" x="30" y="' + (24 + 21 * i) + '">' + e[1] + "</text>";
      });
      var bar = v.show === 2 ? 10 : 20;
      return out + '<line class="axis" x1="12" y1="322" x2="' + f2(12 + bar * o.scale) + '" y2="322"/><text class="lab" x="12" y="340">' + (v.show === 2 ? "1 nm" : "2 nm") + "</text>";
    },
  };
})());
