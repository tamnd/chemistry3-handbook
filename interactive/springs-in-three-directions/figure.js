/* P6, chapter 8: one atom of a crystal on six springs, to turn in space, and its shakes one after the other; see figure.yaml. */
chbFigure("springs-in-three-directions", (function () {
  var S = chbSpace, W = 440, H = 270, GREY = "#6B7280";
  var AXES = [{ d: [1, 0, 0], c: "#1D4ED8", en: "left and right", vi: "trái và phải" }, { d: [0, 1, 0], c: "#0F6868", en: "up and down", vi: "lên và xuống" },
    { d: [0, 0, 1], c: "#B45309", en: "back and forth", vi: "trước và sau" }];
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { squares: 2 * v.shakes, heat: v.shakes * 8.31446261815324, say: ["none", "one", "two", "all"][v.shakes] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 138, cy: 135, scale: 92 }, all = [], vi = t.lang === "vi", out;
      function at(d, s) { return S.place([d[0] * s, d[1] * s, d[2] * s], o, true); }
      function line(p, q, z, color, wide, more) {
        all.push({ z: z, svg: '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '" style="stroke:' + color + '" stroke-width="' + wide + '" stroke-linecap="round"' + (more || "") + "/>" });
      }
      function ball(q, r, fill, k) {
        all.push({ z: q.z, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(r * q.f) + '" fill="' + fill + '" fill-opacity="' + k + '" stroke="#1a1a1a" stroke-width="1"/>' });
      }
      AXES.forEach(function (a, i) {
        [-1, 1].forEach(function (s) {
          var j, p, q, end = at(a.d, s), mid = at(a.d, 0), dx = end.x - mid.x, dy = end.y - mid.y, l = Math.hypot(dx, dy), n = 14, nx = l > 1 ? -dy / l : 0, ny = l > 1 ? dx / l : 0;
          function zig(j) {                              // a corner of the zigzag, put to the side on the paper
            var w = at(a.d, s * (0.16 + 0.70 * j / n)), h = (j === 0 || j === n ? 0 : j % 2 ? 5 : -5) * Math.min(1, l / 40);
            return { x: w.x + h * nx, y: w.y + h * ny, z: w.z };
          }
          for (j = 0; j < n; j++) { p = zig(j); q = zig(j + 1); line(p, q, (p.z + q.z) / 2, a.c, 1.6); }
          ball(end, 11, "#D5D9E0", 1);
          if (i < v.shakes) {                            // the way of this shake, as a thick line with a light ball at its end
            line(at(a.d, 0), at(a.d, 0.34 * s), at(a.d, 0.36 * s).z + 0.01, a.c, 6);
            ball(at(a.d, 0.36 * s), 10, a.c, 0.35);
          }
        });
      });
      ball(at([0, 0, 0], 0), 16, "#57606B", 1);
      out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      AXES.forEach(function (a, i) {
        var y = 76 + 34 * i, on = i < v.shakes;
        out += '<line x1="284" y1="' + (y - 4) + '" x2="304" y2="' + (y - 4) + '" stroke="' + (on ? a.c : GREY) + '" stroke-width="' + (on ? 5 : 1) + '"/>';
        out += '<text class="lab" x="312" y="' + y + '" style="fill:' + (on ? a.c : GREY) + '">' + (vi ? a.vi : a.en) + "</text>";
      });
      return out + '<text class="lab" x="284" y="190">' + (vi ? "năng lượng: " : "energy: ") + (v.shakes === 0 ? "0" : (v.shakes === 1 ? "" : v.shakes) + "kT") + "</text>";
    }
  };
})());
