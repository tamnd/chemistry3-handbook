/* O1, chapter 6: plane light through a tube of sugar water. The angle is 66.5 times the length in dm times the mass in each millilitre.
   The dials are seen by an eye that looks toward the lamp, and a positive angle is with the clock. See figure.yaml. */
chbFigure("light-turns-in-the-tube", (function () {
  var W = 440, H = 210, LIGHT = "#B45309", WATER = "#1F6FB5", Y = 78;
  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function dial(x, y, r, angle) {
    var a = angle * Math.PI / 180, u = 0.86 * r * Math.sin(a), w = 0.86 * r * Math.cos(a), out = "", k, b;
    for (k = 0; k < 360; k += 30) {
      b = k * Math.PI / 180;
      out += '<line class="grid" x1="' + (x + r * Math.sin(b)).toFixed(1) + '" y1="' + (y - r * Math.cos(b)).toFixed(1) + '" x2="' + (x + 0.88 * r * Math.sin(b)).toFixed(1) + '" y2="' + (y - 0.88 * r * Math.cos(b)).toFixed(1) + '"/>';
    }
    return '<circle class="line" fill="none" cx="' + x + '" cy="' + y + '" r="' + r + '" style="stroke-width:1.2"/>' + out +
      '<line x1="' + (x - u).toFixed(1) + '" y1="' + (y + w).toFixed(1) + '" x2="' + (x + u).toFixed(1) + '" y2="' + (y - w).toFixed(1) + '" stroke-width="3.5" stroke-linecap="round" style="' + ink("stroke", LIGHT) + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var angle = 66.5 * v.length / 10 * v.sugar;
      return { angle: angle, say: v.sugar === 0 ? "water" : "turned" };
    },
    draw: function (v, m, t) {
      var x0 = 86, x1 = x0 + 11 * v.length, dark = Math.round(10 + 80 * v.sugar);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        '<line x1="8" y1="' + Y + '" x2="340" y2="' + Y + '" stroke-width="5" style="' + ink("stroke", LIGHT, 40) + '"/>' +
        dial(44, Y, 28, 0) +
        '<rect x="' + x0 + '" y="' + (Y - 18) + '" width="' + (x1 - x0) + '" height="36" stroke-width="1.5" style="' + ink("fill", WATER, dark) + ";fill-opacity:0.8;" + ink("stroke", "#475569") + '"/>' +
        '<text class="lab" x="' + (x0 + x1) / 2 + '" y="' + (Y + 38) + '" text-anchor="middle">' + v.length + " cm</text>" +
        dial(382, Y, 46, m.angle) +
        '<text class="lab" x="382" y="' + (Y + 70) + '" text-anchor="middle">' + (m.angle > 0 ? "+" : "") + (Math.round(10 * m.angle) / 10).toFixed(1).replace(".", t.lang === "vi" ? "," : ".") + "°</text>" +
        '<line class="axis" x1="' + x0 + '" y1="178" x2="' + (x0 + 220) + '" y2="178"/>' +
        [0, 5, 10, 15, 20].map(function (k) { return '<line class="axis" x1="' + (x0 + 11 * k) + '" y1="174" x2="' + (x0 + 11 * k) + '" y2="182"/><text class="num" x="' + (x0 + 11 * k) + '" y="196" text-anchor="middle">' + k + "</text>"; }).join("");
    },
  };
})());
