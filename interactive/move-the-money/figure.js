/* E2, chapter 14: some millions for two measures, and the lives that both save together; see figure.yaml. */
chbFigure("move-the-money", (function () {
  var W = 460, H = 262, X0 = 46, X1 = 440, Y0 = 206, Y1 = 26, TOP = 70;
  var RED = "#BE123C", BLUE = "#0369A1", DARK = "#1F2328";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function savedA(x) { return 40 * (1 - Math.exp(-x / 3)); }
  function savedB(y) { return 25 * (1 - Math.exp(-y / 6)); }
  function px(share) { return X0 + (X1 - X0) * share / 100; }
  function py(lives) { return Y0 - (Y0 - Y1) * lives / TOP; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.money * v.share / 100, y = v.money - x, a = savedA(x), b = savedB(y);
      var nextA = savedA(x + 0.1) - a, nextB = savedB(y + 0.1) - b, slope = 40 / 3 * Math.exp(-x / 3) - 25 / 6 * Math.exp(-y / 6), say;
      if (Math.abs(slope) < 0.1) say = "top";
      else if (slope > 0) say = v.share >= 100 ? "all" : "to-a";
      else say = "to-b";
      return { lives: a + b, nextA: nextA, nextB: nextB, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, x, a, low = [], high = [], here = px(v.share), saved = savedA(v.money * v.share / 100), left = v.share > 60;
      for (k = 0; k <= 100; k++) {
        x = v.money * k / 100;
        a = savedA(x);
        low.push(t.f2(px(k)) + "," + t.f2(py(a)));
        high.push(t.f2(px(k)) + "," + t.f2(py(a + savedB(v.money - x))));
      }
      out += '<polygon fill="' + RED + '" fill-opacity="0.25" points="' + X0 + "," + Y0 + " " + low.join(" ") + " " + X1 + "," + Y0 + '"/>';
      out += '<polygon fill="' + BLUE + '" fill-opacity="0.25" points="' + low.join(" ") + " " + high.slice().reverse().join(" ") + '"/>';
      out += '<polyline fill="none" stroke-width="2.2" ' + ink("stroke", DARK) + ' points="' + high.join(" ") + '"/>';
      out += '<path class="axis" fill="none" d="M' + X0 + " " + Y1 + "V" + Y0 + "H" + X1 + '"/>';
      for (k = 0; k <= 60; k += 20) out += '<line class="tick" x1="' + (X0 - 5) + '" y1="' + t.f2(py(k)) + '" x2="' + X0 + '" y2="' + t.f2(py(k)) + '"/>' + text("num", X0 - 8, py(k) + 4, t.num(k, 0), "end");
      for (k = 0; k <= 100; k += 25) out += '<line class="tick" x1="' + t.f2(px(k)) + '" y1="' + Y0 + '" x2="' + t.f2(px(k)) + '" y2="' + (Y0 + 5) + '"/>' + text("num", px(k), Y0 + 19, t.num(k, 0));
      out += text("num", (X0 + X1) / 2, Y0 + 40, vi ? "phần tiền cho biện pháp A, tính bằng phần trăm" : "share of the money for measure A, in percent");
      out += text("num", X0, 15, vi ? "số người được cứu" : "lives saved", "start");
      out += '<line stroke-width="5" x1="' + t.f2(here) + '" y1="' + Y0 + '" x2="' + t.f2(here) + '" y2="' + t.f2(py(saved)) + '" ' + ink("stroke", RED) + "/>";
      out += '<line stroke-width="5" x1="' + t.f2(here) + '" y1="' + t.f2(py(saved)) + '" x2="' + t.f2(here) + '" y2="' + t.f2(py(m.lives)) + '" ' + ink("stroke", BLUE) + "/>";
      out += '<circle r="4" cx="' + t.f2(here) + '" cy="' + t.f2(py(m.lives)) + '" ' + ink("fill", DARK) + "/>";
      /* The number stands above the highest point of the curve that lies over or under it, so the curve never runs through it. */
      for (k = 0, a = py(m.lives); k <= 100; k++) if ((left ? here - px(k) : px(k) - here) >= 0 && Math.abs(px(k) - here) <= 40) a = Math.min(a, +high[k].split(",")[1]);
      out += text("num", here + (left ? -9 : 9), a - 9, t.num(m.lives, 1), left ? "end" : "start");
      out += '<rect x="262" y="6" width="12" height="9" fill="' + RED + '" fill-opacity="0.6"/>' + text("num", 279, 15, vi ? "nhờ A" : "by A", "start");
      out += '<rect x="352" y="6" width="12" height="9" fill="' + BLUE + '" fill-opacity="0.6"/>' + text("num", 369, 15, vi ? "nhờ B" : "by B", "start");
      return out;
    },
  };
})());
