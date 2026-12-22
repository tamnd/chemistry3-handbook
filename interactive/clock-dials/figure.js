/* P2, chapter 6: the vitamin C clock with three sliders. Above, a glass for each minute; below, on the same time axis,
   the curves of vitamin C and of iodine. The curves and the switch are the smooth clock of sims/P2/one-by-one in the
   WebAssembly bundle of P2 (chbSim.oneByOne); a glass is blue when its time is after the switch. The temperature changes
   the slow step with an assumed activation energy; see figure.yaml. The colours are those of the stills of chapter 6. */
chbFigure("clock-dials", (function () {
  var W = 400, H = 226, VITC = "#D9730D", IODINE = "#7A3E12", STARCH = "#1F2F7A";
  var C100 = 3.263, M100 = 6.8718, K40 = 0.57e-3, RATIO = 1e4;               // mmol/L, L/(mmol s)
  var EA = 56, GAS = 8.31446261815324e-3, T40 = 313.15;                      // kJ/mol assumed; kJ/(mol K); K
  var END = 300, NT = 301, X0 = 38, X1 = 380, Y0 = 186, Y1 = 80, TOP = 5;

  function need(x, what) {
    if (x === null) throw new Error("the bundle P2 refuses " + what);
    return x;
  }
  function mix(v) {
    var c0 = C100 * v.c / 100, m0 = M100 * v.m / 100;
    var k0 = K40 * Math.exp(-EA / GAS * (1 / (v.temp + 273.15) - 1 / T40));
    return { c0: c0, m0: m0, k0: k0, at: need(chbSim.oneByOne.switch(c0, m0, k0, RATIO * k0), "the switch") };
  }
  function X(t) { return X0 + (X1 - X0) * t / END; }
  function Y(c) { return Y0 - (Y0 - Y1) * c / TOP; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (more || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = mix(v), moved = (v.c !== 100) + (v.m !== 100) + (v.temp !== 40);
      return { c0: s.c0, m0: s.m0, at: s.at,
        say: !moved ? "start" : moved > 1 ? (s.at > END ? "late" : "many") : v.c !== 100 ? "vitc" : v.m !== 100 ? "iodide" : "warm" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", s = mix(v), i, x;
      var y = need(chbSim.oneByOne.curve(s.c0, s.m0, s.k0, RATIO * s.k0, END, NT), "the curve");
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');

      // a glass for each minute
      for (i = 0; i <= 300; i += 60) {
        x = X(i);
        out.push('<rect class="fill-grid" x="' + (x - 14).toFixed(1) + '" y="18" width="28" height="30" fill-opacity="0.45"/>');
        if (i > s.at) out.push('<rect x="' + (x - 14).toFixed(1) + '" y="18" width="28" height="30" fill="' + STARCH + '" style="fill:color-mix(in srgb, ' + STARCH + ' 88%, var(--ink, #1a1a1a))"/>');
        out.push('<path class="glass" d="M' + (x - 14).toFixed(1) + ",8 v41 h28 v-41" + '"/>');
      }

      // the axes, on the same times
      out.push(line("axis", X0, Y0, X1 + 8, Y0), line("axis", X0, Y0, X0, Y1 - 8));
      for (i = 0; i <= 300; i += 60) out.push(line("tick", X(i), Y0, X(i), Y0 + 4), text("num", X(i), Y0 + 15, i));
      for (i = 0; i <= 5; i++) out.push(line("tick", X0 - 4, Y(i), X0, Y(i)), i % 1 ? "" : text("num", X0 - 7, Y(i) + 3.5, i, "end"));
      out.push(text("lab", X1 + 8, Y0 + 31, '<tspan class="it">t</tspan> (s)', "end"), text("lab", X0 + 6, Y1 - 8, '<tspan class="it">c</tspan> (mmol/L)', "start"));

      // the recipe, dashed, as soon as something is changed
      if (v.c !== 100 || v.m !== 100 || v.temp !== 40) {
        out.push(line("ref", X(0), Y(C100), X(C100 / (K40 * M100 * M100)), Y0));
      }
      [[2, VITC], [1, IODINE]].forEach(function (q) {
        var pts = [], j;
        for (j = 0; j < NT; j++) pts.push(X(j).toFixed(2) + "," + Y(Math.min(y[3 * j + q[0]], TOP + 0.2)).toFixed(2));
        out.push('<polyline fill="none" stroke-width="2.2" stroke-linejoin="round" ' + ink("stroke", q[1]) + ' points="' + pts.join(" ") + '"/>');
      });

      // names on the curves
      var late = s.at > END, half = Math.min(s.at, END) * 0.42, c = s.c0 * (1 - half / s.at);
      var steep = s.at < 80, vx = steep ? X(200) : X(half) + 7, vy = steep ? Y0 - 6 : Y(c) - 5;
      out.push('<text font-size="11" x="' + vx.toFixed(1) + '" y="' + vy.toFixed(1) + '" ' + ink("fill", VITC) + ">vitamin C</text>");
      if (!late) {
        var from = s.at + 0.55 * (END - s.at), h = y[3 * Math.round(from) + 1];
        if (END - s.at > 60) out.push('<text font-size="11" x="' + (X(from) + 9).toFixed(1) + '" y="' + (Y(h) + 15).toFixed(1) + '" ' + ink("fill", IODINE) + ">iodine</text>");
        out.push(line("ref", X(s.at), Y0, X(s.at), 56));
        var right = s.at < 200;
        out.push(text("lab", right ? Math.max(X(s.at) + 5, X0 + 76) : X(s.at) - 5, 66, (vi ? "chuyển màu: " : "the switch: ") + t.num(s.at, 0) + " s", right ? "start" : "end"));
      }
      return out.join("");
    },
  };
})());
