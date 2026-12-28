/* M3, chapter 3: one line of a powder and the size of its crystals. The area below the curve stays the same. See figure.yaml. */
chbFigure("narrow-and-broad", (function () {
  var W = 480, H = 320, CLAY = "#B45309", GREY = "#64748B", AT = 35.15, BASE = 272, HIGH = 215;
  function x(a) { return 40 + (a - 34) / 2.4 * 400; }
  function wide(size) { return 0.9 * 0.15406 / (size * Math.cos(AT / 2 * Math.PI / 180)) * 180 / Math.PI; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { width: wide(v.size), planes: v.size / 0.2551, say: v.size <= 15 ? "hill" : v.size < 85 ? "peak" : "needle" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      function curve(size) {
        var w = wide(size), h = HIGH * size / 200, p = [], i, a;
        for (i = 0; i <= 600; i += 1) { a = 34 + 2.4 * i / 600; p.push(t.f2(x(a)) + " " + t.f2(BASE - h * Math.exp(-4 * Math.LN2 * Math.pow((a - AT) / w, 2)))); }
        return p.join("L");
      }
      [10, 200].forEach(function (s) { out.push('<path d="M' + curve(s) + '" style="fill:none;stroke:' + GREY + ';stroke-width:1;stroke-dasharray:4 3"/>'); });
      out.push('<path d="M' + x(34) + " " + BASE + "L" + curve(v.size) + "L" + x(36.4) + " " + BASE + 'Z" style="fill:' + CLAY + ';fill-opacity:0.22;stroke:none"/>');
      out.push('<path d="M' + curve(v.size) + '" style="fill:none;stroke:' + CLAY + ';stroke-width:2.4"/>');
      out.push('<line class="axis" x1="40" y1="' + BASE + '" x2="440" y2="' + BASE + '"/>');
      for (k = 0; k <= 4; k += 1) out.push('<line class="axis" x1="' + t.f2(x(34 + k / 2)) + '" y1="272" x2="' + t.f2(x(34 + k / 2)) + '" y2="277"/><text class="lab" x="' + t.f2(x(34 + k / 2)) + '" y="292" text-anchor="middle">' + String(34 + k / 2).replace(".", vi ? "," : ".") + "</text>");
      out.push('<text class="lab" x="240" y="312" text-anchor="middle">' + (vi ? "góc 2θ, độ" : "angle 2θ, degrees") + "</text>");
      out.push('<text class="lab" x="440" y="40" text-anchor="end" style="font-weight:700;fill:' + CLAY + '">' + v.size + " nm</text>");
      out.push('<text class="num" x="440" y="62" text-anchor="end">' + (vi ? "nét đứt: 10 và 200 nm" : "broken: 10 and 200 nm") + "</text>");
      return out.join("");
    },
  };
})());
