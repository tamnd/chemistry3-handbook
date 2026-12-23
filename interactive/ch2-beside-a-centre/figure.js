/* A2, chapter 12: (S)-2-bromobutane along the bond from the CH2 group to the centre. The front turns. See figure.yaml. */
chbFigure("ch2-beside-a-centre", (function () {
  var W = 400, H = 300, CX = 200, CY = 156, R = 62, INK = "#5A6470", BACK = [["Br", 0], ["CH3", 120], ["H", 240]], GAP = 60;
  var FRONT = [["Ha", 0, "#1D4ED8"], ["Me", 240, "#5A6470"], ["Hb", 120, "#B45309"]];

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function sub(name) {
    var low = '<tspan font-size="75%" dy="4">';
    return name === "CH3" || name === "Me" ? "CH" + low + "3</tspan>" : name === "Ha" ? "H" + low + "a</tspan>" : name === "Hb" ? "H" + low + "b</tspan>" : name;
  }
  /* Where the group of the front with the place `start` stands, with the clock from Br, 0 to 360 degrees. */
  function at(start, turn) { return ((GAP + start + turn) % 360 + 360) % 360; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "none" },
    model: function (v) {
      var here = { ha: at(0, v.turn), hb: at(120, v.turn), me: at(240, v.turn) };
      here.say = here.ha === 60 ? "ha" : here.hb === 60 ? "hb" : here.me === 60 ? "me" : here.ha % 120 === 0 ? "over" : "between";
      return here;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], fan = ["M" + CX + " " + CY], a;
      function spot(angle, r) { return [t.f2(CX + r * Math.sin(angle * Math.PI / 180)), t.f2(CY - r * Math.cos(angle * Math.PI / 180))]; }
      function text(angle, r, name, hex) {
        var p = spot(angle, r);
        out.push('<text class="lab" x="' + p[0] + '" y="' + t.f2(Number(p[1]) + 5) + '" text-anchor="middle" font-weight="bold" style="font-size:16px;' + ink("fill", hex) + '">' + sub(name) + "</text>");
      }
      function bond(angle, from, to, hex, wide) {
        var p = spot(angle, from), q = spot(angle, to);
        out.push('<line x1="' + p[0] + '" y1="' + p[1] + '" x2="' + q[0] + '" y2="' + q[1] + '" stroke-width="' + wide + '" style="' + ink("stroke", hex) + '"/>');
      }
      for (a = GAP - 50; a <= GAP + 50; a += 5) fan.push("L" + spot(a, 134).join(" "));
      out.push('<path d="' + fan.join("") + 'Z" style="fill:color-mix(in srgb, #F2C230 40%, var(--paper, #ffffff))"/>');
      BACK.forEach(function (b) { bond(b[1], R, 98, INK, 3); text(b[1], 116, b[0], INK); });
      out.push('<circle class="bg" cx="' + CX + '" cy="' + CY + '" r="' + R + '" stroke-width="2" style="' + ink("stroke", INK) + '"/>');
      FRONT.forEach(function (f) { bond(at(f[1], v.turn), 0, 82, f[2], 4); text(at(f[1], v.turn), 101, f[0], f[2]); });
      return out.join("");
    },
  };
})());
