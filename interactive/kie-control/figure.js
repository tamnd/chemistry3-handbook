/* O3, chapter 8: two passes in a row, and the time that H and D need for them. The still picture is figs/O3/o3-08-hidden-behind-a-step.py. */
chbFigure("kie-control", (function () {
  var W = 460, H = 318, RT = 0.008314462618 * 298.15, LIGHT = "#0F6868", HEAVY = "#86198F";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra ? " " + extra : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, extra) {
    return "<line " + extra + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"/>';
  }
  // a road through points, flat at each of them
  function road(p, Y) {
    var out = [], i, k, u;
    for (i = 1; i < p.length; i++) for (k = 0; k <= 30; k++) {
      u = (1 - Math.cos(Math.PI * k / 30)) / 2;
      out.push((p[i - 1][0] + (p[i][0] - p[i - 1][0]) * k / 30).toFixed(2) + "," + Y(p[i - 1][1] + (p[i][1] - p[i - 1][1]) * u).toFixed(2));
    }
    return out.join(" ");
  }
  function Y(e) { return 176 - 2.55 * e; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = 1 / (1 + Math.exp(-v.second / RT));
      return { share: c, seen: 1 + c * (v.real - 1), say: c < 0.1 ? "hidden" : c > 0.9 ? "full" : "part" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], top = 38 + v.second, UNIT = 40;
      out.push('<polyline fill="none" stroke-width="2" stroke-dasharray="6 4" ' + ink("stroke", HEAVY) + ' points="' + road([[230, 13], [325, top + RT * Math.log(v.real)], [430, -8]], Y) + '"/>');
      out.push('<polyline class="path" fill="none" points="' + road([[30, 0], [130, 38], [230, 13], [325, top], [430, -8]], Y) + '"/>');
      out.push(text("lab", 130, Y(38) - 12, vi ? "đèo 1: H và D như nhau" : "pass 1: H and D alike"));
      out.push(text("lab", 325, Y(top + RT * Math.log(v.real)) - 10, "D", "middle", ink("fill", HEAVY)), text("lab", 325, Y(top) + 20, "H", "middle", ink("fill", LIGHT)));
      out.push(text("lab", 325, Y(top) + 38, vi ? "đèo 2" : "pass 2"));
      out.push(text("lab", 44, 226, vi ? "thời gian ở hai đèo" : "time at the two passes", "start"));
      [["H", 1, LIGHT, 238], ["D", v.real, HEAVY, 268]].forEach(function (r) {
        var a = UNIT * (1 - m.share), b = UNIT * m.share * r[1];
        out.push(text("lab", 28, r[3] + 16, r[0], "middle", ink("fill", r[2])));
        out.push('<rect class="fill-ink" opacity="0.3" x="44" y="' + r[3] + '" width="' + t.f2(a) + '" height="21"/>');
        out.push('<rect x="' + t.f2(44 + a) + '" y="' + r[3] + '" width="' + t.f2(b) + '" height="21" ' + ink("fill", r[2]) + "/>");
        out.push(text("num", 44 + a + b + 8, r[3] + 15, t.num(r[1] === 1 ? 1 : m.seen, 2), "start"));
      });
      out.push('<rect class="fill-ink" opacity="0.3" x="44" y="299" width="12" height="12"/>', text("lab", 62, 310, vi ? "đèo 1" : "pass 1", "start"));
      out.push('<rect x="130" y="299" width="6" height="12" ' + ink("fill", LIGHT) + '/><rect x="136" y="299" width="6" height="12" ' + ink("fill", HEAVY) + "/>", text("lab", 148, 310, vi ? "đèo 2" : "pass 2", "start"));
      return out.join("");
    },
  };
})());
