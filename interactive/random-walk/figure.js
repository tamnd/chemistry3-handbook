/* B1, chapter 1: a walk by chance in space, seen from above. The numbers by chance are those of Park and Miller, so each walk is the same on every
   machine. The dashed circle is the outline of the ball whose radius is the typical distance. See figure.yaml. */
chbFigure("random-walk", (function () {
  var W = 420, H = 300, PX = 46, CX = 210, CY = 146, STEP = 0.1, KEPT = {};
  function walk(number) {
    if (KEPT[number]) return KEPT[number];
    var s = 1000 + 7919 * number, p = [0, 0, 0], out = [p];
    function chance() { s = s * 16807 % 2147483647; return s / 2147483647; }
    for (var k = 0; k < 20; k++) chance();
    for (k = 0; k < 400; k++) {
      var z = 2 * chance() - 1, a = 2 * Math.PI * chance(), q = Math.sqrt(1 - z * z);
      p = [p[0] + STEP * q * Math.cos(a), p[1] + STEP * q * Math.sin(a), p[2] + STEP * z];
      out.push(p);
    }
    KEPT[number] = out;
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = walk(v.walk)[v.n], far = Math.sqrt(p[0] * p[0] + p[1] * p[1] + p[2] * p[2]), typical = STEP * Math.sqrt(v.n);
      return { time: 1000 * v.n * STEP * STEP / 60, far: far, typical: typical,
        say: v.n === 0 ? "start" : far < 0.5 * typical ? "near" : far > 1.5 * typical ? "far" : "about" };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, way = walk(v.walk).slice(0, v.n + 1).map(function (p) { return f2(CX + PX * p[0]) + " " + f2(CY - PX * p[1]); }), end = way[way.length - 1].split(" ");
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      if (v.n) out += '<circle fill="none" stroke="#0F766E" stroke-width="1.6" stroke-dasharray="6 4" cx="' + CX + '" cy="' + CY + '" r="' + f2(PX * m.typical) + '"/>' +
        '<path fill="none" stroke="#6B7280" stroke-width="1.1" stroke-linejoin="round" d="M' + way.join("L") + '"/>';
      out += '<circle fill="#FFFFFF" stroke="#1F2328" stroke-width="1.8" cx="' + CX + '" cy="' + CY + '" r="4.5"/>';
      if (v.n) out += '<circle fill="#1F2328" cx="' + end[0] + '" cy="' + end[1] + '" r="4.5"/>';
      out += '<line class="axis" x1="20" x2="' + (20 + PX) + '" y1="272" y2="272"/><line class="axis" x1="20" x2="20" y1="268" y2="276"/><line class="axis" x1="' + (20 + PX) + '" x2="' + (20 + PX) + '" y1="268" y2="276"/>';
      return out + '<text class="lab" x="' + (20 + PX / 2) + '" y="292" text-anchor="middle">1 µm</text>';
    }
  };
})());
