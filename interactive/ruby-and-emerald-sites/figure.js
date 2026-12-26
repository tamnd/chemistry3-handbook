/* I2, chapter 5: the place of a chromium ion in ruby and in emerald, from the records 1000017 and 1539823. The reader changes the stone, lets the
   reach grow and turns the picture. See figure.yaml. */
chbFigure("ruby-and-emerald-sites", (function () {
  var S = chbSpace, W = 440, H = 330, CX = 220, CY = 165, SCALE = 31;      // pixels for one angstrom
  var CR = ["#CBD2DA", "#1F2328"];
  var PAINT = { O: S.COLOURS.O, Al: ["#B8A9C9", "#1F2328"], Be: ["#A7D49B", "#1F2328"], Si: ["#E3C08F", "#1F2328"] };
  // places round the chromium ion in picometres: the atom, x, y, z with z along the axis of the crystal, distance
  var STONES = [
    [["O", -92.2, -137.4, 83.8, 185.5], ["O", 165.1, -11.1, 83.8, 185.5], ["O", -72.9, 148.6, 83.8, 185.5], ["O", -145.8, 0, -132.8, 197.2], ["O", 72.9, -126.3, -132.8, 197.2], ["O", 72.9, 126.3, -132.8, 197.2],
      ["Al", 0, 0, -265.5, 265.5], ["Al", -238, -137.4, -49, 279.2], ["Al", 238, -137.4, -49, 279.2], ["Al", 0, 274.9, -49, 279.2],
      ["Al", 0, -274.9, 167.6, 321.9], ["Al", -238, 137.4, 167.6, 321.9], ["Al", 238, 137.4, 167.6, 321.9]],
    [["O", 69.1, 151.4, 96.6, 192.4], ["O", -165.7, -15.8, 96.6, 192.4], ["O", 96.5, -135.5, 96.6, 192.4], ["O", -96.5, -135.5, -96.6, 192.4], ["O", -69.1, 151.4, -96.6, 192.4], ["O", 165.7, -15.8, -96.6, 192.4],
      ["Be", 0, 266.9, 0, 266.9], ["Be", -231.2, -133.5, 0, 266.9], ["Be", 231.2, -133.5, 0, 266.9],
      ["Si", -72.7, -223.9, -230.5, 329.5], ["Si", 230.3, 49, -230.5, 329.5], ["Si", -157.5, 174.9, -230.5, 329.5], ["Si", 157.5, 174.9, 230.5, 329.5], ["Si", 72.7, -223.9, 230.5, 329.5], ["Si", -230.3, 49, 230.5, 329.5]]];

  function far(a) { return a[4]; }
  function near(v) { return STONES[v.stone - 1].filter(function (a) { return far(a) <= v.reach; }); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var all = near(v), o = all.filter(function (a) { return a[0] === "O"; }).length;
      var last = all.reduce(function (d, a) { return Math.max(d, far(a)); }, 0);
      return { oxygen: o, other: all.length - o, last: last,
        say: !o ? "none" : o < 6 ? "three" : all.length === 6 ? "six" : v.stone === 1 ? "ruby" : "emerald" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: CX, cy: CY, scale: SCALE }, out = [], vi = t.lang === "vi";
      function ball(p, r, paint, word) {
        var a = S.place(p, o), px = r * SCALE * a.f, f = Math.max(10, 0.95 * px);
        out.push({ z: a.z, svg: '<circle class="atom" cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(px) + '" fill="' + paint[0] + '"/>' +
          '<text class="symbol" x="' + t.f2(a.x) + '" y="' + t.f2(a.y + 0.36 * f) + '" font-size="' + t.f2(f) + '" fill="' + paint[1] + '" text-anchor="middle">' + word + "</text>" });
      }
      near(v).forEach(function (a) {
        var p = [a[1] / 100, a[2] / 100, a[3] / 100];
        if (a[0] === "O") {
          var ends = [0.23, 0.8].map(function (d) { return S.place(p.map(function (x) { return d * x; }), o); });
          out.push({ z: S.place(p, o).z / 2, svg: S.line([ends[0].x, ends[0].y], [ends[1].x, ends[1].y], "stick", t.f2) });
        }
        ball(p, a[0] === "O" ? 0.42 : 0.4, PAINT[a[0]], a[0]);
      });
      ball([0, 0, 0], 0.46, CR, "Cr");
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) +
        '<text class="lab" x="10" y="20">' + (v.stone === 1 ? "ruby" : vi ? "ngọc lục bảo" : "emerald") + "</text>";
    },
  };
})());
