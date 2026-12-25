/* T2, chapter 1: the clock of diffusion on two rulers in powers of ten. The time is way^2 / (2 D). */
chbFigure("stw-clock", (function () {
  var W = 440, H = 220, LEFT = 40, STEP = 60, D = [5.2e-10, 2.5e-5];
  var WAYS = [["1 µm", "1 µm"], ["10 µm", "10 µm"], ["0.1 mm", "0,1 mm"], ["1 mm", "1 mm"], ["1 cm", "1 cm"], ["10 cm", "10 cm"], ["1 m", "1 m"]];

  function px(k) { return LEFT + STEP * (k + 6); }
  function two(x) { return Number(x.toPrecision(2)); }
  function spoken(s, vi) {
    var units = [[1e-6, "µs", "µs"], [1e-3, "ms", "ms"], [1, "s", "s"], [60, "min", "min"], [3600, "h", "h"], [86400, "days", "ngày"], [3.156e7, "years", "năm"]], i = 0, x;
    while (i < 6 && s >= (i === 4 ? 2 : 0.995) * units[i + 1][0]) { i++; }
    x = two(s / units[i][0]);
    return (vi ? String(x).replace(".", ",") : x) + " " + (x === 1 && !vi && i > 4 ? units[i][1].slice(0, -1) : units[i][vi ? 2 : 1]);
  }
  function length(m, vi) {
    var units = [[1e-6, "µm"], [1e-3, "mm"], [1e-2, "cm"], [1, "m"]], i = 0, x;
    while (i < 3 && m >= 0.995 * units[i + 1][0]) { i++; }
    x = two(m / units[i][0]);
    return (vi ? String(x).replace(".", ",") : x) + " " + units[i][1];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var way = Math.pow(10, v.tens), time = way * way / (2 * D[v.gas]);
      return { way: 1000 * way, time: time, say: time < 0.5 ? "blink" : time < 3600 ? "wait" : time < 864000 ? "long" : "never" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x = px(v.tens), side = v.tens < -4.5 ? "start" : v.tens > -1.5 ? "end" : "middle";
      out.push('<rect class="fill-soft" x="12" y="52" width="416" height="30"/>');
      out.push('<rect class="fill-soft" x="12" y="138" width="416" height="30"/>');
      for (k = -6; k <= 0; k++) {
        out.push('<line class="grid" x1="' + px(k) + '" y1="82" x2="' + px(k) + '" y2="138"/>');
        out.push('<text class="num" x="' + px(k) + '" y="71" text-anchor="middle">' + WAYS[k + 6][vi ? 1 : 0] + "</text>");
        out.push('<text class="num" x="' + px(k) + '" y="157" text-anchor="middle">' + spoken(Math.pow(10, 2 * k) / (2 * D[v.gas]), vi) + "</text>");
      }
      out.push('<text class="lab" x="12" y="24" text-anchor="start">' + (vi ? "quãng đường" : "the way") + "</text>");
      out.push('<text class="lab" x="12" y="204" text-anchor="start">' + (vi ? "thời gian" : "the time") + "</text>");
      out.push('<text class="lab" x="428" y="24" text-anchor="end">' + (v.gas ? (vi ? "hơi nước trong không khí" : "water vapour in air") : (vi ? "đường trong nước" : "sugar in water")) + "</text>");
      out.push('<line class="path" x1="' + t.f2(x) + '" y1="82" x2="' + t.f2(x) + '" y2="138"/>');
      out.push('<line class="path" x1="' + t.f2(x) + '" y1="46" x2="' + t.f2(x) + '" y2="56"/><line class="path" x1="' + t.f2(x) + '" y1="164" x2="' + t.f2(x) + '" y2="176"/>');
      out.push('<circle class="dot" r="6" cx="' + t.f2(x) + '" cy="110"/>');
      out.push('<text class="lab" x="' + t.f2(x) + '" y="42" text-anchor="' + side + '">' + length(m.way / 1000, vi) + "</text>");
      out.push('<text class="lab" x="' + t.f2(x) + '" y="190" text-anchor="' + side + '">' + spoken(m.time, vi) + "</text>");
      return out.join("");
    },
  };
})());
