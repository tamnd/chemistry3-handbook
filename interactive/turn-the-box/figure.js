/* A3, chapter 1: lamp, slit, grating, slit, cup and detector on a plate, to turn. x to the right, y up, z to the reader, in centimetres of a
   model, as in figs/A3/a3-01-turn-the-box.py. See figure.yaml. */
chbFigure("turn-the-box", (function () {
  var S = chbSpace, W = 420, H = 340, INK = "#374151", GOLD = "#E0B93A", GREEN = "#16A34A", MID = [-0.5, 0, 1.4], NEAR = 0.8;
  var LAMP = [-6, 0, 2.4], SLIT1 = [-2.5, 0, 0.25], GRATING = [1, 0, -1.9], SLIT2 = [2.3, 0, 0.7], CUP = [3.3, 0, 2.7], SEER = [4.3, 0, 4.7];
  var PARTS = [LAMP, SLIT1, GRATING, SLIT2, CUP, SEER];
  var WORDS = { en: ["lamp", "slit", "grating", "slit", "cup", "detector"], vi: ["đèn", "khe", "cách tử", "khe", "cốc", "đầu dò"] };

  function shift(p) { return [p[0] - MID[0], p[1] - MID[1], p[2] - MID[2]]; }
  function hidden(turn, tilt) {
    var q = PARTS.map(function (p) { return S.view(shift(p), turn, tilt); });
    return q.map(function (a) {
      return q.some(function (b) { return b[2] > a[2] + 0.01 && Math.hypot(a[0] - b[0], a[1] - b[1]) < NEAR; });
    });
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var h = hidden(v.turn, v.tilt), n = h.filter(function (x) { return x; }).length;
      return { hidden: n, say: v.tilt >= 60 ? "above" : h[2] && h[3] && h[4] ? "green" : h[1] && h[2] ? "white" : n ? "some" : "open" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 21 }, all = [], boxes = [], out;
      function at(p) { return S.place(shift(p), o, true); }
      function shape(ps, fill, edge, wide, clear) {
        return '<polygon points="' + ps.map(function (p) { var q = at(p); return t.f2(q.x) + "," + t.f2(q.y); }).join(" ") + '" fill="' + fill + '" stroke="' + edge +
          '" stroke-width="' + wide + '" stroke-linejoin="round"' + (clear ? ' fill-opacity="' + clear + '"' : "") + "/>";
      }
      function beam(a, b, colour) {
        var p = at(a), q = at(b);
        all.push({ z: (p.z + q.z) / 2, svg: '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '" stroke="' + colour +
          '" stroke-width="4" stroke-linecap="round"/>' });
      }
      function half(a, b, s) { return [0, 1, 2].map(function (k) { return a[k] + s * (b[k] - a[k]); }); }
      // an upright plate with its middle at p, along the level direction u, from a to b
      function plate(p, u, a, b, h, fill, lines) {
        var n = Math.hypot(u[0], u[1]), c = u[0] / n, s = u[1] / n, svg, k, f, g;
        function spot(x, y) { return [p[0] + x * c, p[1] + y, p[2] + x * s]; }
        svg = shape([spot(a, -h), spot(b, -h), spot(b, h), spot(a, h)], fill, INK, 1);
        for (k = 1; k < lines; k++) {
          f = at(spot(a + (b - a) * k / lines, -h));
          g = at(spot(a + (b - a) * k / lines, h));
          svg += '<line x1="' + t.f2(f.x) + '" y1="' + t.f2(f.y) + '" x2="' + t.f2(g.x) + '" y2="' + t.f2(g.y) + '" stroke="' + INK + '" stroke-width="0.5"/>';
        }
        all.push({ z: at(spot((a + b) / 2, 0)).z, svg: svg });
      }
      // an upright box: its upper face and the sides that look to the reader
      function cube(p, r, h, fill, edge) {
        var svg = "", turn = v.turn * Math.PI / 180;
        [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach(function (d) {
          if (d[1] * Math.cos(turn) - d[0] * Math.sin(turn) <= 0.001) return;
          var e = [-d[1], d[0]];
          function spot(s, y) { return [p[0] + r * (d[0] + s * e[0]), p[1] + y, p[2] + r * (d[1] + s * e[1])]; }
          svg += shape([spot(-1, -h), spot(1, -h), spot(1, h), spot(-1, h)], fill, edge, 1, 0.75);
        });
        svg += shape([[-1, -1], [1, -1], [1, 1], [-1, 1]].map(function (d) { return [p[0] + r * d[0], p[1] + h, p[2] + r * d[1]]; }), fill, edge, 1, 0.9);
        all.push({ z: at(p).z, svg: svg });
      }
      // a label at the first free place around its part, never outside the picture
      function word(p, text) {
        var q = at(p), w = 7 * text.length + 4, best = null, tries = [];
        [0, 1, 2, 3].forEach(function (k) {
          var far = 29 + 14 * k;
          tries.push([q.x, q.y - far + 4], [q.x, q.y + far + 6], [q.x + far + w / 2 - 4, q.y + 4], [q.x - far - w / 2 + 4, q.y + 4]);
        });
        tries.forEach(function (a) {
          if (best) return;
          var b = [a[0] - w / 2, a[1] - 12, a[0] + w / 2, a[1] + 4];
          if (b[0] < 3 || b[2] > W - 3 || b[1] < 3 || b[3] > H - 3) return;
          if (boxes.some(function (c) { return b[0] < c[2] && b[2] > c[0] && b[1] < c[3] && b[3] > c[1]; })) return;
          best = a;
          boxes.push(b);
        });
        return best ? '<text class="lab" text-anchor="middle" x="' + t.f2(best[0]) + '" y="' + t.f2(best[1]) + '">' + text + "</text>" : "";
      }

      PARTS.forEach(function (p) { var q = at(p); boxes.push([q.x - 12, q.y - 15, q.x + 12, q.y + 15]); });
      var d = [GRATING[0] - LAMP[0], GRATING[2] - LAMP[2]], e = [SEER[0] - GRATING[0], SEER[2] - GRATING[2]], lamp = at(LAMP);
      out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += shape([[-7, -1.1, -2.9], [6, -1.1, -2.9], [6, -1.1, 5.7], [-7, -1.1, 5.7]], "#9CA3AF", "#9CA3AF", 1, 0.22);
      plate(GRATING, [1, 0.12], -1, 1, 0.9, "#D1D5DB", 18);
      [SLIT1, SLIT2].forEach(function (p, i) {
        var u = i ? [-e[1], e[0]] : [-d[1], d[0]];
        plate(p, u, -0.9, -0.12, 0.9, "#9CA3AF", 0);
        plate(p, u, 0.12, 0.9, 0.9, "#9CA3AF", 0);
      });
      beam(LAMP, SLIT1, GOLD);
      beam(SLIT1, half(SLIT1, GRATING, 0.5), GOLD);
      beam(half(SLIT1, GRATING, 0.5), GRATING, GOLD);
      beam(GRATING, half(GRATING, SLIT2, 0.5), GREEN);
      beam(half(GRATING, SLIT2, 0.5), SLIT2, GREEN);
      beam(SLIT2, CUP, GREEN);
      beam(CUP, SEER, GREEN);
      cube(CUP, 0.42, 0.85, "#BFDDF7", "#5B6472");
      cube(SEER, 0.42, 0.5, "#6FA8A8", "#0F6868");
      all.push({ z: lamp.z, svg: '<circle cx="' + t.f2(lamp.x) + '" cy="' + t.f2(lamp.y) + '" r="9" fill="#FDE68A" stroke="#A16207" stroke-width="1.6"/>' });
      out += S.paint(all);
      PARTS.forEach(function (p, i) { out += word(p, WORDS[t.lang === "vi" ? "vi" : "en"][i]); });
      return out;
    }
  };
})());
