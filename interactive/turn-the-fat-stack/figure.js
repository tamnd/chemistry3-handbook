/* E3, chapter 3: a block of fat molecules in form IV (two chains thick) and in form V (three chains thick); see figure.yaml. Lengths in nm. */
chbFigure("turn-the-fat-stack", (function () {
  var S = chbSpace, W = 440, H = 300, STRAIGHT = "#A16207", BENT = "#4D7C0F", BACK = "#1F2937", D = 0.45, KINK = 0.16;
  function paler(hex, s) {
    return "#" + [1, 3, 5].map(function (k) { var c = parseInt(hex.substr(k, 2), 16); return ("0" + Math.round(c + s * (255 - c)).toString(16)).slice(-2); }).join("");
  }
  // One fork: the back at height y0, two straight chains one way (dir) and a bent one the other way. x is the place of the first prong, h the place of the handle.
  function fork(list, x, h, y0, dir, len, lean, z) {
    function at(px, y) { return [px + lean * y, y, z]; }
    var end = y0 + dir * len, low = y0 - dir * len, mid = y0 - dir * len / 2;
    list.push([STRAIGHT, at(x, y0 + dir * 0.08), at(x, end)], [STRAIGHT, at(x + D, y0 + dir * 0.08), at(x + D, end)]);
    list.push([BENT, at(h, y0 - dir * 0.08), at(h + KINK, mid)], [BENT, at(h + KINK, mid), at(h, low)]);
    list.push([BACK, at(Math.min(x, h), y0), at(Math.max(x + D, h), y0)]);
  }
  function block(form) {
    var list = [], j, k, n, x;
    for (j = -2; j <= 2; j++) for (n = 0; n < 2; n++) {
      if (form === 4) for (k = 0; k < 4; k++) {
        x = (k - 2) * 3 * D;
        fork(list, x, x, 4.5 * (n - 0.5), 1, 2.1, 0.22, j * D * 1.1);
        fork(list, x + D, x + 2 * D, 4.5 * (n - 0.5), -1, 2.1, 0.22, j * D * 1.1);
      } else for (k = 0; k < 6; k++) {
        x = (k - 3) * 2 * D;
        fork(list, x, x, 6.4 * (n - 0.5) + 1.03, 1, 2.03, 0.36, j * D * 1.1);
        fork(list, x + D, x + D, 6.4 * (n - 0.5) - 1.03, -1, 2.03, 0.36, j * D * 1.1);
      }
    }
    return list;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = Math.abs(v.tilt);
      return { chains: v.form === 4 ? 2 : 3, thick: v.form === 4 ? 4.5 : 6.4, melts: v.form === 4 ? 27.5 : 33.8, say: a <= 15 ? "side" : a >= 70 ? "end" : "slant" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 160, cy: 150, scale: 19 }, vi = t.lang === "vi", f2 = t.f2, all = [];
      block(v.form).forEach(function (r) {
        var a = S.place(r[1], o, true), b = S.place(r[2], o, true), z = (a.z + b.z) / 2;
        all.push({ z: z, svg: '<line x1="' + f2(a.x) + '" y1="' + f2(a.y) + '" x2="' + f2(b.x) + '" y2="' + f2(b.y) + '" stroke-linecap="round" stroke-width="' + (r[0] === BACK ? 3.4 : 2.8) + '" stroke="' + paler(r[0], Math.max(0.02, Math.min(0.62, 0.3 - z / 9))) + '"/>' });
      });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      out += '<text class="num" x="312" y="52">' + (vi ? "dạng " : "form ") + (v.form === 4 ? "IV" : "V") + "</text>";
      [[STRAIGHT, vi ? "mạch thẳng" : "straight chain"], [BENT, vi ? "mạch gấp khúc" : "bent chain"], [BACK, "glycerol"]].forEach(function (r, i) {
        out += '<line x1="312" y1="' + (78 + 24 * i) + '" x2="328" y2="' + (78 + 24 * i) + '" stroke-width="4" stroke-linecap="round" ' + 'stroke="' + (i === 2 ? "currentColor" : r[0]) + '"/><text class="lab" x="336" y="' + (82 + 24 * i) + '">' + r[1] + "</text>";
      });
      return out;
    },
  };
})());
