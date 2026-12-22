/* P2, chapter 2: the acid molecules of a flask, and hydroxide ions that come one by one. */
chbFigure("titration-particles", (function () {
  var W = 400, H = 270, X0 = 112, Y0 = 14, CW = 46, CH = 46;
  /* 24 places in a grid of 6 by 4, in a mixed order: the first 12 for acid or hydroxide, the others for sodium. */
  var CELL = [8, 15, 4, 19, 1, 22, 12, 11, 17, 6, 21, 2, 9, 14, 0, 23, 5, 18, 3, 13, 20, 7, 16, 10];
  var ACID = "#B69155", BASE = "#A895C5", NA = "#AB8CF2";

  function place(k) {
    var i = CELL[k];
    return [X0 + CW * (i % 6 + 0.5) + 7 * Math.sin(5 * i + 1), Y0 + CH * (Math.floor(i / 6) + 0.5) + 6 * Math.cos(7 * i + 2)];
  }
  function sign(x, y, r, plus) {
    return '<path stroke="#1a1a1a" stroke-width="1.3" fill="none" d="M' + (x - r).toFixed(2) + " " + y.toFixed(2) + "h" + 2 * r +
      (plus ? "m" + -r + " " + -r + "v" + 2 * r : "") + '"/>';
  }
  function disc(x, y, r, fill) {
    return '<circle cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '" r="' + r + '" fill="' + fill + '" stroke="#1a1a1a" stroke-width="0.8"/>';
  }
  function hydrogen(x, y, k) { return disc(x + 13 * Math.cos(k), y + 13 * Math.sin(k), 5.5, "#ffffff"); }
  function acid(x, y, k) { return hydrogen(x, y, k) + disc(x, y, 11, ACID); }
  function ethanoate(x, y) { return disc(x, y, 11, ACID) + sign(x, y, 5, false); }
  function hydroxide(x, y, k) { return hydrogen(x, y, k) + disc(x, y, 10.5, BASE) + sign(x, y, 5, false); }
  function sodium(x, y) { return disc(x, y, 8, NA) + sign(x, y, 4, true); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var acidLeft = Math.max(0, v.n - v.b), baseLeft = Math.max(0, v.b - v.n);
      return { acid: acidLeft, base: baseLeft,
        say: v.b === 0 ? "start" : acidLeft ? "acid" : baseLeft ? "base" : "equal" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k, p, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var liquid = m.acid ? "#E4ECF3" : m.base ? "#F2BCD4" : "#FAE7EF";
      /* the burette and the flask */
      var level = 24 + 6 * v.b;
      out.push('<rect x="40" y="' + level + '" width="18" height="' + (118 - level) + '" fill="#D6CBE4"/>');
      out.push('<path class="glass" d="M40 12V118L47 126V146H51V126L58 118V12"/>');
      out.push('<path class="glass" d="M41 134H57"/>');
      out.push('<path d="M29.5 208H68.5L82 236H16Z" fill="' + liquid + '"/>');
      out.push('<path class="glass" d="M41 158V184L16 236H82L57 184V158"/>');
      /* the enlarged part */
      out.push('<rect class="box" x="' + X0 + '" y="' + Y0 + '" width="' + 6 * CW + '" height="' + 4 * CH + '" rx="8" style="fill:' + liquid + '"/>');
      out.push('<path class="ref" d="M66 214L' + X0 + " " + (Y0 + 4 * CH - 6) + "M60 208L" + X0 + " " + (Y0 + 8) + '"/>');
      for (k = 0; k < Math.max(v.n, v.b); k++) {
        p = place(k);
        out.push(k >= v.n ? hydroxide(p[0], p[1], k) : k < v.b ? ethanoate(p[0], p[1]) : acid(p[0], p[1], k));
      }
      for (k = 0; k < v.b; k++) { p = place(12 + k); out.push(sodium(p[0], p[1])); }
      /* the names */
      var row = [[118, acid(0, 0, 5.5), vi ? "axit" : "acid"], [178, ethanoate(0, 0), "ethanoate"],
        [274, sodium(0, 0), "Na⁺"], [344, hydroxide(0, 0, 5.5), "OH⁻"]];
      row.forEach(function (r) {
        out.push('<g transform="translate(' + r[0] + ' 226)">' + r[1] + '</g><text class="lab" x="' + (r[0] + 19) + '" y="230">' + r[2] + "</text>");
      });
      out.push('<text class="tick" x="' + X0 + '" y="258">' + (vi ? "không vẽ các phân tử nước" : "the water molecules are left out") + "</text>");
      return out.join("");
    },
  };
})());
