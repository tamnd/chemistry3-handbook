/* I3, chapter 10: one turn of the wheel of hydrogenation, station by station. S is the alkene, R the alkyl group, RH the alkane, L the phosphine. See figure.yaml. */
chbFigure("turn-the-hydrogen-wheel", (function () {
  var W = 480, H = 330, INK = "#64748B", HUE = { H: "#B45309", Cl: "#15803D", L: "#7C3AED", S: "#1D4ED8", R: "#1D4ED8" }, BRINGS = { H: 1, Cl: 1, L: 2, S: 2, R: 1 };
  var CHARGED = { H: 1, Cl: 1, R: 1 };                          // these count minus one each for the oxidation number
  // the neighbours on the places n, nw, ne, sw, se, s. A dash is an empty place.
  var STATIONS = [["-", "-", "L", "L", "L", "Cl"], ["-", "-", "-", "L", "L", "Cl"], ["H", "H", "-", "L", "L", "Cl"], ["H", "H", "S", "L", "L", "Cl"], ["-", "H", "R", "L", "L", "Cl"],
    ["-", "-", "-", "L", "L", "Cl"]];
  var PLACE = [[0, -76], [-72, -34], [72, -34], [-72, 38], [72, 38], [0, 80]];
  var NAMES = ["door", "open", "hydrogen", "full", "over", "again"], ROMAN = { 1: "I", 3: "III" }, SPOT = [null, 0, 1, 2, 3, 0];
  function total(k) { return STATIONS[k].reduce(function (n, x) { return n + (BRINGS[x] || 0); }, 9); }                 // rhodium brings nine
  function state(k) { return STATIONS[k].reduce(function (n, x) { return n + (CHARGED[x] || 0); }, 0); }
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '" style="' + (style || "") + '">' + s + "</text>"; }
  function ball(x, y, r, s, hue, bold) {
    return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" style="fill:var(--paper, #ffffff);stroke:none"/><circle cx="' + x + '" cy="' + y + '" r="' + r + '" style="fill:' + hue +
      ";fill-opacity:" + (bold ? 0.3 : 0.12) + ";stroke:" + hue + ";stroke-width:" + (bold ? 3 : 1.6) + '"/>' + word(x, y + 5, s, "middle", bold ? "font-weight:700" : "");
  }
  function arrow(t, a, b, hue, wide) {                          // from a to b with a head
    var d = Math.hypot(b[0] - a[0], b[1] - a[1]), u = [(b[0] - a[0]) / d, (b[1] - a[1]) / d], c = [b[0] - 8 * u[0], b[1] - 8 * u[1]];
    return '<line x1="' + t.f2(a[0]) + '" y1="' + t.f2(a[1]) + '" x2="' + t.f2(c[0]) + '" y2="' + t.f2(c[1]) + '" style="stroke:' + hue + ";stroke-width:" + wide + '"/><polygon points="' +
      [b, [c[0] - 4.5 * u[1], c[1] + 4.5 * u[0]], [c[0] + 4.5 * u[1], c[1] - 4.5 * u[0]]].map(function (p) { return t.f2(p[0]) + "," + t.f2(p[1]); }).join(" ") + '" style="fill:' + hue + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { count: total(v.step), state: state(v.step), say: NAMES[v.step] }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], c = [118, 180], r = 76, k, now = SPOT[v.step];
      var at = [[c[0], c[1] - r], [c[0] + r, c[1]], [c[0], c[1] + r], [c[0] - r, c[1]]], numbers = [1, 2, 3, 4].map(total);
      function round(a) { return [c[0] + r * Math.sin(a * Math.PI / 180), c[1] - r * Math.cos(a * Math.PI / 180)]; }     // with the clock from the top
      for (k = 0; k < 4; k += 1) {
        var lit = v.step === k + 2, pts = [];
        for (var a = 19; a <= 64; a += 5) pts.push(round(90 * k + a));
        out.push('<polyline points="' + pts.map(function (p) { return t.f2(p[0]) + "," + t.f2(p[1]); }).join(" ") + '" style="fill:none;stroke:' + (lit ? "#BE123C" : INK) + ";stroke-width:" +
          (lit ? 3.4 : 2) + '"/>', arrow(t, round(90 * k + 62), round(90 * k + 72), lit ? "#BE123C" : INK, lit ? 3.4 : 2));
      }
      out.push(arrow(t, [30, 44], [98, 95], v.step === 1 ? "#BE123C" : INK, v.step === 1 ? 3.4 : 2));
      at.forEach(function (p, i) { out.push(ball(p[0], p[1], 17, String(numbers[i]), i === now ? "#1D4ED8" : INK, i === now)); });
      out.push(ball(26, 36, 17, String(total(0)), v.step === 0 ? "#1D4ED8" : INK, v.step === 0));
      out.push(word(96, 56, "L", "middle", "fill:" + HUE.L), word(192, 118, "H\u2082", "middle", "fill:" + HUE.H), word(192, 262, "S", "middle", "fill:" + HUE.S), word(40, 118, "RH", "middle", "fill:" + HUE.R));
      out.push(word(c[0], c[1] + 5, "electron" + (vi ? "" : "s")));
      out.push('<rect x="244" y="10" width="228" height="246" rx="6" style="fill:none;stroke:' + INK + ';stroke-width:1.6"/>');
      var o = [358, 130], line = STATIONS[v.step];
      line.forEach(function (s, i) {
        var p = [o[0] + PLACE[i][0], o[1] + PLACE[i][1]];
        if (s === "-") return;
        out.push('<line x1="' + o[0] + '" y1="' + o[1] + '" x2="' + p[0] + '" y2="' + p[1] + '" style="stroke:' + INK + ';stroke-width:3"/>');
      });
      line.forEach(function (s, i) { if (s !== "-") out.push(ball(o[0] + PLACE[i][0], o[1] + PLACE[i][1], 19, s, HUE[s], false)); });
      out.push(ball(o[0], o[1], 22, "Rh", INK, true));
      out.push(word(358, 246, m.count + (vi ? " electron, rhodium(" : " electrons, rhodium(") + ROMAN[m.state] + ")"));
      out.push(word(12, 297, vi ? "L phosphine, S alkene" : "L phosphine, S alkene", "start"), word(12, 319, vi ? "R nhóm alkyl, RH alkane" : "R alkyl group, RH alkane", "start"));
      return out.join("");
    },
  };
})());
