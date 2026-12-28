/* T4, chapter 10: the ring of palladium, one step at a time. The four stations stand on a wheel, and the two counted electrons move from holder to holder.
   Step 1: ethene lies down. Step 2: water comes. Step 3: a hydrogen moves and ethanal leaves. Step 4: two copper ions take the electrons. */
chbFigure("palladium-round", (function () {
  var W = 440, H = 300, X = 220, Y = 150, A = 122, B = 84, PLUM = "#6B3FA0", BROWN = "#8F5B00";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + '"'; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.step, k = s % 4;
      return { charge: k === 3 ? 0 : 2, ethanal: Math.floor((s + 1) / 4), copper: 2 * Math.floor(s / 4), say: k === 0 ? (s ? "copper" : "start") : ["", "cloud", "bond", "metal"][k] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k = v.step % 4, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      function words(x, y, w, size, more) { out.push('<text class="lab" text-anchor="middle" x="' + t.f2(x) + '" y="' + t.f2(y) + '" style="font-size:' + size + 'px"' + (more || "") + ">" + w + "</text>"); }
      function at(deg) { var a = deg * Math.PI / 180; return [X + A * Math.cos(a), Y - B * Math.sin(a)]; }
      function arc(from, to, on) {
        var p = [], j, n, q, r, u;
        for (j = 0; j <= 20; j++) { p.push(at(from + (to - from) * j / 20)); }
        n = p.length; q = p[n - 1]; r = p[n - 3]; u = Math.atan2(q[1] - r[1], q[0] - r[0]);
        out.push('<path d="M' + p.map(function (z) { return t.f2(z[0]) + " " + t.f2(z[1]); }).join(" L") + '" fill="none" stroke-width="' + (on ? 5 : 2) + '" ' + ink("stroke", PLUM) + "/>");
        out.push('<path d="M' + [[q[0] + 6 * Math.cos(u), q[1] + 6 * Math.sin(u)], [q[0] + 10 * Math.cos(u + 2.5), q[1] + 10 * Math.sin(u + 2.5)], [q[0] + 10 * Math.cos(u - 2.5), q[1] + 10 * Math.sin(u - 2.5)]]
          .map(function (z) { return t.f2(z[0]) + " " + t.f2(z[1]); }).join(" L") + ' Z" ' + ink("fill", PLUM) + "/>");
      }
      // the wheel, clockwise from the top: free metal, ethene on it, chain on it, metal without charge
      [[66, 20], [-20, -46], [226, 200], [160, 114]].forEach(function (a, j) { arc(a[0], a[1], v.step > 0 && (v.step - 1) % 4 === j); });
      [["Pd²⁺", ""], ["CH₂=CH₂", vi ? "trên Pd²⁺" : "on Pd²⁺"], ["HO–CH₂–CH₂–Pd", vi ? "điện tích +2" : "charge +2"], ["Pd⁰", ""]].forEach(function (w, j) {
        var p = at(90 - 90 * j), on = j === k, rx = j === 2 ? 72 : j === 1 ? 46 : 34;
        out.push('<ellipse cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" rx="' + rx + '" ry="22" fill="' + PLUM + '" fill-opacity="' + (on ? 0.2 : 0) + '" stroke="' + (on ? PLUM : "none") + '"/>');
        words(p[0], p[1] + (w[1] ? -2 : 5), w[0], 14); if (w[1]) { words(p[0], p[1] + 14, w[1], 12); }
      });
      // what comes in and what leaves
      words(X + 145, Y - 74, "+ ethene", 13);
      words(X + 145, Y + 84, "+ H₂O, − H⁺", 13);
      words(X - 145, Y + 84, "− CH₃CHO, − H⁺", 13);
      words(X - 145, Y - 74, "2 Cu²⁺ → 2 Cu⁺", 13);
      // the two electrons, in the middle, with their holder
      for (i = 0; i < 2; i++) { out.push('<circle cx="' + (X - 9 + 18 * i) + '" cy="' + (Y - 12) + '" r="6" ' + ink("fill", k === 0 && v.step ? BROWN : k === 3 ? PLUM : "#0F6868") + "/>"); }
      words(X, Y + 12, vi ? "hai electron ở" : "two electrons:", 12);
      words(X, Y + 29, (vi ? { start: "ethene", copper: "hai ion đồng", cloud: "ethene", bond: "liên kết C–Pd", metal: "palladium" } : { start: "ethene", copper: "two coppers", cloud: "ethene", bond: "bond C–Pd", metal: "palladium" })[m.say], 14);
      return out.join("");
    }
  };
})());
