/* I1, chapter 5: one hundred particles, ammonia molecules and atoms of metal. The slider sets how many are metal. See figure.yaml. */
chbFigure("thin-to-strong", (function () {
  var W = 440, H = 290, X = 14, Y = 14, STEP = 25.5, BLUE = "#1E3A8A", BRONZE = "#B87333";
  var FREE = [44, 18, 71, 87, 11, 58, 84, 2, 5, 30, 36, 39, 53, 63, 66, 69, 90, 92, 96, 99], IONS = [46, 26, 50, 79, 32, 8, 74, 14, 20, 23, 48, 41, 55, 61, 77, 81, 94, 98, 3, 89];
  function place(p) {
    var x = p % 10, y = Math.floor(p / 10);
    return [X + STEP * (x + 0.5) + 4 * Math.sin(12.9 * p), Y + STEP * (y + 0.5) + 4 * Math.cos(7.3 * p)];
  }
  function dot(p, r, style) { return '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + r + '" style="' + style + '"/>'; }
  function box(x, y, w, h, style) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" style="' + style + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { ammonia: (100 - v.share) / v.share, say: v.share < 4 ? "thin" : v.share < 8 ? "layers" : "metal" }; },
    draw: function (v, m) {
      var n = v.share, side = 10 * STEP, metal = m.say === "metal", i, k, p, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(box(X, Y, side, side, "fill:" + (metal ? "#F1DCC4" : "#E3EAF7") + ";stroke:#1a1a1a;stroke-width:1"));
      if (!metal) for (i = 0; i < n; i++) out.push(dot(place(FREE[i]), 27, "fill:#5B7FD6;fill-opacity:0.45;stroke:" + BLUE + ";stroke-width:1"));
      for (i = 0; i < 100; i++) {
        p = place(i);
        k = FREE.indexOf(i);
        if (k >= 0 && k < n) out.push(dot(p, metal ? 3 : 4, "fill:" + BLUE));
        else if (IONS.indexOf(i) >= 0 && IONS.indexOf(i) < n) out.push(dot(p, 7.5, "fill:#CBD2DA;stroke:#1a1a1a;stroke-width:1") + '<path d="M' + (p[0] - 3.5) + " " + p[1] + "h7M" + p[0] + " " + (p[1] - 3.5) + 'v7" style="stroke:#1a1a1a;stroke-width:1.4;fill:none"/>');
        else out.push(dot(p, 5, "fill:#0353C9;fill-opacity:0.28"));
      }
      out.push('<clipPath id="alm-flask"><circle cx="356" cy="170" r="66"/></clipPath>');
      out.push('<g clip-path="url(#alm-flask)">' + box(286, 150, 140, 90, "fill:" + (metal ? BRONZE : BLUE)) + (m.say === "layers" ? box(286, 150, 140, 26, "fill:" + BRONZE) : "") + "</g>");
      out.push('<circle cx="356" cy="170" r="66" style="fill:none;stroke:var(--ink, #1a1a1a);stroke-width:2"/>');
      out.push('<path d="M344 105V62M368 105V62" style="fill:none;stroke:var(--ink, #1a1a1a);stroke-width:2"/>');
      out.push('<text class="lab" text-anchor="middle" x="356" y="262">' + n + " : " + (100 - n) + "</text>");
      return out.join("");
    }
  };
})());
