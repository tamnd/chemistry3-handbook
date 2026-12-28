/* I3, chapter 11: one turn of the wheel of rhodium that makes acetyl iodide, station by station. Ac is the acetyl group. See figure.yaml. */
chbFigure("walk-the-rhodium-wheel", (function () {
  var W = 480, H = 322, INK = "#64748B", HOT = "#BE123C", ON = "#1D4ED8", HUE = { I: "#9D174D", CO: "#0F6868", CH3: "#B45309", C: "#0F6868", O: "#C2410C" };
  var BRINGS = { CO: 2, I: 1, CH3: 1, Ac: 1 }, CHARGED = { I: 1, CH3: 1, Ac: 1 };       // the second list counts minus one each for the oxidation number
  // the neighbours on the places n, nw, ne, sw, se, s. A dash is no neighbour, a zero is the empty place of the third station.
  var STATIONS = [["-", "CO", "CO", "I", "I", "-"], ["CH3", "CO", "CO", "I", "I", "I"], ["Ac", "I", "CO", "I", "I", "0"], ["Ac", "I", "CO", "I", "I", "CO"], ["-", "CO", "CO", "I", "I", "-"]];
  var PLACE = [[0, -66], [-72, -28], [72, -28], [-72, 34], [72, 34], [0, 70]];
  var NAMES = ["square", "methyl", "acetyl", "full", "again"], ROMAN = { 1: "I", 3: "III" };
  function total(k) { return STATIONS[k].reduce(function (n, x) { return n + (BRINGS[x] || 0); }, 9) + 1; }            // rhodium brings nine, the charge of the ion one
  function state(k) { return STATIONS[k].reduce(function (n, x) { return n + (CHARGED[x] || 0); }, 0) - 1; }
  function sign(s) { return s === "CH3" ? "CH\u2083" : s; }
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '" style="' + (style || "") + '">' + s + "</text>"; }
  function bar(x1, y1, x2, y2) { return '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" style="stroke:' + INK + ';stroke-width:3"/>'; }
  function ball(x, y, r, s, hue, bold) {
    return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" style="fill:var(--paper, #ffffff);stroke:none"/><circle cx="' + x + '" cy="' + y + '" r="' + r + '" style="fill:' + hue +
      ";fill-opacity:" + (bold ? 0.3 : 0.12) + ";stroke:" + hue + ";stroke-width:" + (bold ? 3 : 1.6) + '"/>' + word(x, y + 5, sign(s), "middle", bold ? "font-weight:700" : "");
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
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], c = [118, 160], r = 76, k, now = v.step % 4;
      var at = [[c[0], c[1] - r], [c[0] + r, c[1]], [c[0], c[1] + r], [c[0] - r, c[1]]];
      function round(a) { return [c[0] + r * Math.sin(a * Math.PI / 180), c[1] - r * Math.cos(a * Math.PI / 180)]; }     // with the clock from the top
      for (k = 0; k < 4; k += 1) {
        var lit = v.step === k + 1, pts = [];
        for (var a = 19; a <= 64; a += 5) pts.push(round(90 * k + a));
        out.push('<polyline points="' + pts.map(function (p) { return t.f2(p[0]) + "," + t.f2(p[1]); }).join(" ") + '" style="fill:none;stroke:' + (lit ? HOT : INK) + ";stroke-width:" +
          (lit ? 3.4 : 2) + '"/>', arrow(t, round(90 * k + 62), round(90 * k + 72), lit ? HOT : INK, lit ? 3.4 : 2));
      }
      at.forEach(function (p, i) { out.push(ball(p[0], p[1], 17, String(total(i)), i === now ? ON : INK, i === now)); });
      out.push(word(196, 92, "CH\u2083I", "middle", "fill:" + HUE.I), word(40, 238, "CO", "middle", "fill:" + HUE.CO), word(38, 92, "CH\u2083COI", "middle", "fill:" + HUE.I));
      out.push(word(c[0], c[1] + 5, "electron" + (vi ? "" : "s")));
      out.push('<rect x="244" y="10" width="228" height="276" rx="6" style="fill:none;stroke:' + INK + ';stroke-width:1.6"/>');
      var o = [358, 152], line = STATIONS[v.step];
      line.forEach(function (s, i) {
        var p = [o[0] + PLACE[i][0], o[1] + PLACE[i][1]];
        if (s === "-") return;
        if (s === "0") {
          out.push('<rect x="' + (p[0] - 17) + '" y="' + (p[1] - 17) + '" width="34" height="34" style="fill:none;stroke:#0E7490;stroke-width:2;stroke-dasharray:5 4"/>');
          return;
        }
        out.push(bar(o[0], o[1], p[0], p[1]));
      });
      line.forEach(function (s, i) {
        var x = o[0] + PLACE[i][0], y = o[1] + PLACE[i][1];
        if (s === "Ac") {                                       // the carbon atom on the metal, with its oxygen atom and its methyl group
          out.push(bar(x, y, x - 44, y - 30), bar(x + 2.5, y + 3.5, x + 44.5, y - 26.5), bar(x - 2.5, y - 3.5, x + 39.5, y - 33.5));
          out.push(ball(x - 44, y - 30, 19, "CH3", HUE.CH3, false), ball(x + 42, y - 30, 17, "O", HUE.O, false), ball(x, y, 17, "C", HUE.C, false));
        } else if (s !== "-" && s !== "0") out.push(ball(x, y, 19, s, HUE[s], false));
      });
      out.push(ball(o[0], o[1], 22, "Rh", INK, true));
      out.push(word(358, 276, m.count + (vi ? " electron, rhodium(" : " electrons, rhodium(") + ROMAN[m.state] + ")"));
      out.push(word(12, 310, vi ? "Mỗi trạm là một ion có điện tích 1−, và điện tích ấy được tính là một electron." : "Each station is an ion with the charge 1−. The charge counts as one electron.", "start"));
      return out.join("");
    },
  };
})());
