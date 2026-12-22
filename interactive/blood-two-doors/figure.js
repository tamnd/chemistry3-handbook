/* P2, chapter 9: strong acid in a bottle with a lid and in blood that breathes, and the pH of both against the acid. The
   numbers come from the Go model sims/P2/blood in the bundle of P2. One dot is 1 mmol/L, so a dot of HCO3- that meets
   acid turns into a dot of CO2 at the same place. In the bottle it stays. In the open blood it goes up into the air. The
   graph is that of figs/P2/p2-09-blood-closed-open.py: dashed for the bottle, solid for the open blood. */
chbFigure("blood-two-doors", (function () {
  var W = 420, H = 262, N = 7, CELL = 11.2, R = 3.8, VW = 86, VY = 104, VH = 84, SURF = 98;
  var LEFT = [8, 112], X0 = 246, X1 = 404, Y0 = 212, Y1 = 26, END = 30, LOW = 2, TOP = 9, COUNT = 151;
  var BASE = "#2F5D9B", GAS = "#C9CED6", ACID = "#B3472F";

  function need(x, what) {
    if (x === null) throw new Error("the bundle P2 refuses " + what);
    return x;
  }
  function X(a) { return X0 + (X1 - X0) * a / END; }
  function Y(p) { return Y0 - (Y0 - Y1) * (p - LOW) / (TOP - LOW); }
  function line(cls, x1, y1, x2, y2) {
    return '<line class="' + cls + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>';
  }
  function text(cls, x, y, s, anchor) {
    return '<text class="' + cls + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function dot(x, y, colour) {
    return '<circle class="atom" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + R + '" style="stroke-width:.6" fill="' + colour + '"/>';
  }
  /* 49 places in a mixed order; two dots never touch. */
  function place(k, x0) {
    var i = 18 * k % (N * N);
    return [x0 + 4 + CELL * (i % N + 0.5) + 1.5 * Math.sin(5 * i + 1), VY + 2 + CELL * (Math.floor(i / N) + 0.5) + 1.5 * Math.cos(7 * i + 2)];
  }
  /* The gas above the open blood: seven in a row, and each row is one step higher. */
  function gas(k, x0) {
    var i = 3 * k % N, row = Math.floor(k / N);
    return [x0 + 4 + CELL * (i + 0.5) + 1.5 * Math.sin(5 * k + 1), SURF - 11 - 11.2 * row - 3 * Math.abs(Math.sin(3 * k))];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = need(chbSim.blood.state(v.base, v.kpa, v.acid, 0), "the bottle"), o = need(chbSim.blood.state(v.base, v.kpa, v.acid, 1), "the open blood");
      return { closed: c[0], open: o[0], stay: c[2], gone: o[5], left: o[1],
        say: v.acid === 0 ? "start" : v.acid >= v.base ? "used" : Math.abs(o[0] - 7.4) <= 0.05 ? "healthy" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, p;
      [0, 1].forEach(function (which) {
        var s = need(chbSim.blood.state(v.base, v.kpa, v.acid, which), "a vessel"), x0 = LEFT[which], open = which === 1;
        out.push('<rect class="fill-soft" x="' + x0 + '" y="' + SURF + '" width="' + VW + '" height="' + (VY + VH - SURF) + '" rx="3"/>');
        out.push('<path class="glass" d="M' + x0 + " " + (SURF - 10) + "V" + (VY + VH - 4) + "q0 4 4 4h" + (VW - 8) + "q4 0 4 -4V" + (SURF - 10) + '"/>');
        if (!open) out.push('<rect class="fill-ink" x="' + (x0 - 3) + '" y="' + (SURF - 16) + '" width="' + (VW + 6) + '" height="7" rx="2"/>');
        var base = Math.round(s[1]), co2 = Math.round(s[2]), acid = Math.round(s[3]), was = Math.max(Math.round(v.base), base);
        for (k = 0; k < base; k++) { p = place(k, x0); out.push(dot(p[0], p[1], BASE)); }
        /* the CO2 stands first where the base was, and the CO2 of the start stands behind the base */
        for (k = 0; k < co2; k++) {
          p = place(open ? was + k : k < was - base ? base + k : was + k - (was - base), x0);
          out.push(dot(p[0], p[1], GAS));
        }
        for (k = 0; k < acid; k++) { p = place(open ? k : base + co2 + k, x0); out.push(dot(p[0], p[1], ACID)); }
        if (open) for (k = 0; k < Math.round(s[5]); k++) { p = gas(k, x0); out.push(dot(p[0], p[1], GAS)); }
        out.push(text("lab", x0 + VW / 2, open ? 14 : 74, open ? (vi ? "mở: CO₂ thoát ra" : "open: the CO₂ leaves") : (vi ? "có nắp đậy" : "with a lid")));
        /* the line of this vessel in the graph, and its pH */
        out.push('<line class="' + (open ? "path" : "line") + '"' + (open ? "" : ' stroke-dasharray="5 3.5"') + ' x1="' + (x0 + 4) + '" x2="' + (x0 + 26) + '" y1="202" y2="202"/>');
        out.push(text("lab", x0 + 32, 206, "pH " + t.num(s[0], 2), "start"));
      });
      [[14, BASE, "HCO₃⁻"], [72, GAS, "CO₂"], [120, ACID, "H₃O⁺"]].forEach(function (g) {
        out.push(dot(g[0], 228, g[1]), text("lab", g[0] + 8, 232, g[2], "start"));
      });
      out.push(text("num", 10, 250, vi ? "mỗi chấm: 1 mmol/L" : "one dot: 1 mmol/L", "start"));

      for (k = LOW; k <= TOP; k++) {
        out.push(line("grid", X0, Y(k), X1, Y(k)), text("num", X0 - 6, (Y(k) + 3.5).toFixed(1), k, "end"));
      }
      for (k = 0; k <= END; k += 10) out.push(line("tick", X(k), Y0, X(k), Y0 + 4), text("num", X(k).toFixed(1), Y0 + 16, k));
      out.push(line("axis", X0, Y0, X1 + 6, Y0), line("axis", X0, Y0, X0, Y1 - 6));
      out.push(text("lab", X0, 14, "pH"), text("num", X1 + 8, Y0 + 32, vi ? "axit mạnh thêm vào (mmol/L)" : "strong acid added (mmol/L)", "end"));
      var f = need(chbSim.blood.curve(v.base, v.kpa, END, COUNT), "the curves"), a = [], b = [];
      for (k = 0; k < COUNT; k++) {
        var x = X(END * k / (COUNT - 1)).toFixed(1);
        a.push(x + "," + Y(f[2 * k]).toFixed(1));
        b.push(x + "," + Y(f[2 * k + 1]).toFixed(1));
      }
      out.push('<polyline class="line" stroke-dasharray="5 3.5" points="' + a.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + b.join(" ") + '"/>');
      out.push(line("ref", X(v.acid), Y0, X(v.acid), Y(m.open)));
      out.push('<circle class="dot" cx="' + t.f2(X(v.acid)) + '" cy="' + t.f2(Y(m.closed)) + '" r="3.6"/>');
      out.push('<circle class="dot-a" cx="' + t.f2(X(v.acid)) + '" cy="' + t.f2(Y(m.open)) + '" r="4.2"/>');
      return out.join("");
    },
  };
})());
