/* F1, chapter 1: one temperature on rulers of °C, K and 10³ K/T. The third runs backwards, with uneven steps for even degrees. */
chbFigure("three-rulers", (function () {
  var W = 440, H = 250, NUMBER = "#2F6690", UNIT = "#B3471B", WHOLE = "#0F6868", GREY = "#8A9299", X0 = 84, WIDE = 330, ZERO = 273.15;
  var LOW = 1000 / (100 + ZERO), HIGH = 1000 / ZERO, Y = [44, 100, 204];
  function word(x, y, s, colour, anchor) {
    return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '" style="' + (colour ? "fill:" + colour + ";" : "") + 'font-size:14px">' + s + "</text>";
  }
  function line(x1, y1, x2, y2, colour, wide) {
    return '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" style="stroke:' + colour + ";stroke-width:" + wide + '"/>';
  }
  function dot(x, y) { return '<circle cx="' + x + '" cy="' + y + '" r="5" style="fill:' + WHOLE + ';stroke:#fff"/>'; }
  function even(t) { return X0 + WIDE * t / 100; }
  function back(t) { return X0 + WIDE * (1000 / (t + ZERO) - LOW) / (HIGH - LOW); }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "t" },
    model: function (v) {
      var k = v.t + ZERO, m = 1000 / k;
      return { kelvin: Math.round(k * 100) / 100, mark: Math.round(m * 1000) / 1000, step: Math.round((m - 1000 / (k + 10)) * 1000) / 1000, say: m > (LOW + HIGH) / 2 ? "cold" : "warm" };
    },
    draw: function (v, now, tools) {
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', t, m, x;
      ["°C", "K", "10³ K/T"].forEach(function (name, i) {
        out += word(8, Y[i] + 5, name, i === 2 ? UNIT : NUMBER, "start") + line(X0 - 5, Y[i], X0 + WIDE + 5, Y[i], i === 2 ? UNIT : NUMBER, 1.5);
      });
      for (t = 0; t <= 100; t += 20) {
        out += line(even(t), Y[0] - 4, even(t), Y[0] + 4, NUMBER, 1.2) + word(even(t), Y[0] - 12, t, NUMBER);
        out += line(even(t), Y[1] - 4, even(t), Y[1] + 4, NUMBER, 1.2) + word(even(t), Y[1] - 12, Math.round(t + ZERO), NUMBER);
        out += line(even(t), Y[1] + 5, back(t), Y[2] - 5, GREY, 0.8);
      }
      for (m = 27; m <= 36; m += 1) {
        x = X0 + WIDE * (m / 10 - LOW) / (HIGH - LOW);
        out += line(x, Y[2], x, Y[2] + 5, UNIT, 1.2) + word(x, Y[2] + 22, tools.num(m / 10, 1), UNIT);
      }
      out += line(even(v.t), Y[0], even(v.t), Y[1], WHOLE, 2) + line(even(v.t), Y[1], back(v.t), Y[2], WHOLE, 2.5);
      return out + dot(even(v.t), Y[0]) + dot(even(v.t), Y[1]) + dot(back(v.t), Y[2]);
    },
  };
})());
