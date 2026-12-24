/* F6, chapter 9: the screw of 1862 with the weights of 1869. One turn is per units of weight, and turn is the angle of the cylinder.
   Lithium stands in front when turn is 0. Blue: Li, Na, K, Rb. Green: O, S, Se. Grey: the other cards up to strontium. */
chbFigure("table-that-turns", (function () {
  var W = { H: 1, Li: 7, Be: 9.4, B: 11, C: 12, N: 14, O: 16, F: 19, Na: 23, Mg: 24, Al: 27.4, Si: 28, P: 31, S: 32, Cl: 35.5, K: 39, Ca: 40, Ti: 50, V: 51,
    Cr: 52, Mn: 55, Fe: 56, Co: 59, Cu: 63.4, Zn: 65.2, As: 75, Se: 79.4, Br: 80, Rb: 85.4, Sr: 87.6 };
  var BLUE = "#1D4ED8", GREEN = "#0F6B66", WOOD = "#9A7B4F", CX = 270, R = 150, FLAT = 26, TOP = 40, UNIT = 3.15, END = 92;
  var SODA = ["Li", "Na", "K", "Rb"], SULFUR = ["O", "S", "Se"];
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }
  function off(a, b, per) { var d = (W[b] - W[a]) / per; return 360 * (d - Math.round(d)) || 0; }

  return {
    view: "0 0 540 370",
    model: function (v) {
      var a = off("Li", "Na", v.per), b = off("Li", "K", v.per), c = off("Li", "Rb", v.per);
      return { na: a, k: b, rb: c, mn: off("Li", "Mn", v.per),
        say: v.per === 16 ? "sixteen" : v.per === 15.5 ? "nearly" : Math.abs(a) > 45 || Math.abs(b) > 45 ? "apart" : "near" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="540" height="370"/>'], back = [], front = [], labs = [], w, run = [], side = null;
      function spot(x) {
        var a = 2 * Math.PI * (x - W.Li) / v.per + v.turn * Math.PI / 180;
        return [CX + R * Math.sin(a), TOP + UNIT * x + FLAT * Math.cos(a), Math.cos(a) >= 0];
      }
      function close() { if (run.length > 1) (side ? front : back).push('<polyline points="' + run.join(" ") + '" fill="none" stroke-width="' + (side ? 2 : 1) + '"' + (side ? "" : ' opacity="0.4"') + " " + ink("stroke", WOOD) + "/>"); }
      for (w = 0; w <= END; w += 0.25) {
        var p = spot(w), q = t.f2(p[0]) + "," + t.f2(p[1]);
        if (side !== null && p[2] !== side) { run.push(q); close(); run = []; }
        side = p[2]; run.push(q);
      }
      close();
      [0, END].forEach(function (x) { out.push('<ellipse cx="' + CX + '" cy="' + (TOP + UNIT * x) + '" rx="' + R + '" ry="' + FLAT + '" fill="none" stroke-width="1" ' + ink("stroke", "#8A93A0") + "/>"); });
      [-R, R].forEach(function (x) { out.push('<line class="line" style="stroke-width:1" opacity="0.4" x1="' + (CX + x) + '" y1="' + TOP + '" x2="' + (CX + x) + '" y2="' + (TOP + UNIT * END) + '"/>'); });
      Object.keys(W).forEach(function (s) {
        var p = spot(W[s]), c = SODA.indexOf(s) >= 0 ? BLUE : SULFUR.indexOf(s) >= 0 ? GREEN : "", big = c || s === "Mn";
        (p[2] ? front : back).push('<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="' + (c ? 5 : 3) + '"' + (p[2] ? "" : ' opacity="0.4"') + " " + ink("fill", c || "#6B7280") + "/>");
        if (p[2]) labs.push('<text class="lab" style="font-size:' + (big ? 13 : 10) + 'px" text-anchor="middle" x="' + t.f2(p[0]) + '" y="' + t.f2(p[1] + (big ? 18 : 13)) + '">' + (s === "Co" ? "Ni, Co" : s) + "</text>");
      });
      return out.concat(back, front, labs).join("");
    }
  };
})());
