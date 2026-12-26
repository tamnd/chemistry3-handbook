/* M1, chapter 7: one life of a growing chain, step by step. See figure.yaml. */
chbFigure("life-of-one-radical", (function () {
  var W = 420, H = 216, GAP = 1000 / 228, LIFE = 42.4, BLUE = "#1D4ED8", RED = "#BE123C", GREY = "#6B7280";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.n);
      return { clock: n > 9 ? LIFE : n * GAP, units: Math.min(n, 9), say: n === 0 ? "born" : n > 9 ? "dead" : "grow" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = m.units, dead = m.say === "dead", y = 128, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function text(x, y, words, where) { return '<text class="lab" text-anchor="' + (where || "start") + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '">' + words + "</text>"; }
      function line(a, b, y, hex, w) { return '<line x1="' + t.f2(a) + '" y1="' + y + '" x2="' + t.f2(b) + '" y2="' + y + '" style="stroke-width:' + w + ";" + ink("stroke", hex) + '"/>'; }
      function ball(x, y, r, hex, open) {
        return '<circle r="' + r + '" cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" style="' + (open ? "fill:none;stroke-width:1.3;" + ink("stroke", hex) : ink("fill", hex)) + '"/>';
      }
      function square(x, y) { return '<rect x="' + t.f2(x - 7) + '" y="' + (y - 7) + '" width="14" height="14" style="' + ink("fill", GREY) + '"/>'; }
      // the clock: one full turn is the mean life
      var part = Math.min(m.clock / LIFE, 1), a = 2 * Math.PI * part, i;
      if (part > 0.999) out.push(ball(44, 46, 27, RED).replace("style=\"", "style=\"fill-opacity:.35;"));
      else if (part > 0) out.push('<path d="M44 46 L44 19 A27 27 0 ' + (part > 0.5 ? 1 : 0) + " 1 " + t.f2(44 + 27 * Math.sin(a)) + " " + t.f2(46 - 27 * Math.cos(a)) + ' Z" style="fill-opacity:.35;' + ink("fill", RED) + '"/>');
      out.push('<circle r="28" cx="44" cy="46" style="fill:none;stroke-width:1.6;' + ink("stroke", GREY) + '"/>');
      out.push(text(84, 51, vi ? "một vòng: đời trung bình" : "one turn: the mean life"));
      // the chain
      out.push(line(26, 26 + 20 * n + (dead ? 0 : 0), y, GREY, 2), square(26, y));
      for (i = 1; i <= n; i++) out.push(ball(26 + 20 * i, y, 7.5, BLUE));
      if (!dead) out.push(ball(26 + 20 * n + 18, y, 5, RED));
      // the second chain comes when nine units are there
      if (n === 9) {
        var x = dead ? 236 : 262, z = dead ? y : y - 40;
        if (dead) out.push(line(206, 236, y, RED, 4));
        out.push(line(x, x + 120, z, GREY, 2));
        for (i = 0; i < 6; i++) out.push(ball(x + 20 * i, z, 7.5, BLUE));
        out.push(square(x + 120, z));
        if (!dead) out.push(ball(x - 18, z, 5, RED));
      }
      // the monomers that wait
      out.push(text(26, 172, vi ? "monomer còn chờ" : "monomers that wait"));
      for (i = n; i < 19; i++) out.push(ball(26 + 20 * i, 192, 6, BLUE, true));
      return out.join("");
    }
  };
})());
