/* T2, chapter 2: the flow through a pipe goes with the fourth power of its radius, when the pressure stays the same. */
chbFigure("vsc-fourth-power", (function () {
  var W = 440, H = 290, LEFT = 44, RIGHT = 264, FOOT = 236, TOP = 44;

  function px(r) { return LEFT + (RIGHT - LEFT) * r / 100; }
  function py(f) { return FOOT - (FOOT - TOP) * f; }
  function flow(r) { return Math.pow(r / 100, 4); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = flow(v.radius);
      return { flow: 100 * f, pressure: 1 / f, say: v.radius === 100 ? "full" : v.radius >= 80 ? "little" : v.radius >= 50 ? "half" : "drops" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, line = "", f = flow(v.radius);
      for (i = 0; i <= 4; i++) {
        out.push('<line class="grid" x1="' + LEFT + '" y1="' + t.f2(py(i / 4)) + '" x2="' + RIGHT + '" y2="' + t.f2(py(i / 4)) + '"/>');
        out.push('<text class="num" x="' + (LEFT - 6) + '" y="' + t.f2(py(i / 4) + 4) + '" text-anchor="end">' + 25 * i + "</text>");
        out.push('<text class="num" x="' + px(25 * i) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + 25 * i + "</text>");
      }
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + RIGHT + '" y2="' + FOOT + '"/><line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + LEFT + '" y2="' + TOP + '"/>');
      for (i = 0; i <= 50; i++) { line += (i ? "L" : "M") + t.f2(px(2 * i)) + " " + t.f2(py(flow(2 * i))); }
      out.push('<path class="path" fill="none" d="' + line + '"/>');
      out.push('<circle class="dot" r="6" cx="' + t.f2(px(v.radius)) + '" cy="' + t.f2(py(f)) + '"/>');
      out.push('<text class="lab" x="8" y="22" text-anchor="start">' + (vi ? "lưu lượng, %" : "flow in %") + "</text>");
      out.push('<text class="lab" x="' + ((LEFT + RIGHT) / 2) + '" y="' + (FOOT + 38) + '" text-anchor="middle">' + (vi ? "bán kính, %" : "radius in %") + "</text>");
      out.push('<circle class="ref" fill="none" cx="352" cy="76" r="40"/>');
      out.push('<circle class="fill-soft" cx="352" cy="76" r="' + t.f2(0.4 * v.radius) + '" stroke="currentColor" stroke-width="1.5"/>');
      out.push('<text class="lab" x="352" y="22" text-anchor="middle">' + (vi ? "ống" : "pipe") + "</text>");
      out.push('<rect class="fill-soft" x="322" y="' + t.f2(FOOT - 84 * f) + '" width="60" height="' + t.f2(84 * f) + '"/>');
      out.push('<path class="axis" fill="none" d="M322 142V' + FOOT + 'H382V142"/>');
      out.push('<text class="lab" x="352" y="' + (FOOT + 22) + '" text-anchor="middle">' + (vi ? "nước chảy ra" : "water that comes") + "</text>");
      return out.join("");
    },
  };
})());
