/* E2, chapter 13: clean water at the bench, clean water that made the trip, and the sample; see figure.yaml. Each hill has the same area. */
chbFigure("three-hills", (function () {
  var W = 460, H = 290, X0 = 26, X1 = 440, Y0 = 236, HIGH = 178, LEFT = -0.05, RIGHT = 1.25, BENCH = 0.05, CALM = 0.02, JUMP = 0.4;
  var BLUE = "#0F6868", BROWN = "#7C5A3A", RED = "#BE123C", ORANGE = "#B45309";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, more) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '" ' + (more || "") + ">" + s + "</text>"; }
  function px(r) { return X0 + (X1 - X0) * (r - LEFT) / (RIGHT - LEFT); }
  // the share of a normal hill that lies left of z, by the series of the error function; exact enough for z from -6 to 6
  function left(z) {
    if (z < -6) return 0;
    if (z > 6) return 1;
    var a = z, sum = z, k;
    for (k = 1; k < 200; k++) { a *= z * z / (2 * k + 1); sum += a; }
    return 0.5 + sum * Math.exp(-z * z / 2) / Math.sqrt(2 * Math.PI);
  }
  function hill(mean, s, hex) {
    var out = "", k, r, h;
    for (k = -44; k <= 44; k++) {
      r = mean + s * k / 11; h = HIGH * CALM / s * Math.exp(-k * k / 242);
      if (r < LEFT || r > RIGHT) continue;
      out += (out === "" ? "M" : "L") + px(r).toFixed(1) + " " + (Y0 - h).toFixed(1);
    }
    return '<path fill-opacity="0.18" stroke="none" ' + ink("fill", hex) + ' d="' + out + 'Z"/><path fill="none" stroke-width="2" ' + ink("stroke", hex) + ' d="' + out + '"/>';
  }
  function name(x, hex, s) { return '<rect stroke="none" ' + ink("fill", hex) + ' x="' + x + '" y="8" width="11" height="11"/>' + text(x + 16, 18, s, "start"); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = Math.sqrt(CALM * CALM + JUMP * JUMP * v.dirt * v.dirt), blank = BENCH + v.dirt, line = blank + 3 * s, sample = blank + v.amount;
      var missed = v.amount === 0 ? 0 : 100 * left((line - sample) / s);
      return { blank: blank, limit: 3 * s, missed: missed, s: s, line: line, sample: sample,
        say: v.amount === 0 ? "none" : missed < 5 ? "found" : missed < 95 ? "edge" : "hidden" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, x = px(m.line);
      out += hill(BENCH, CALM, BLUE) + hill(m.blank, m.s, BROWN) + hill(m.sample, m.s, RED);
      out += '<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>';
      for (k = 0; k <= 6; k++) out += '<line class="tick" x1="' + t.f2(px(k / 5)) + '" y1="' + Y0 + '" x2="' + t.f2(px(k / 5)) + '" y2="' + (Y0 + 5) + '"/>' + text(px(k / 5), Y0 + 19, t.num(k / 5, 1));
      out += '<line stroke-width="2.4" stroke-dasharray="6 4" ' + ink("stroke", ORANGE) + ' x1="' + t.f2(x) + '" y1="50" x2="' + t.f2(x) + '" y2="' + Y0 + '"/>';
      out += text(x, 43, vi ? "vạch" : "line", "middle", 'font-weight="bold" ' + ink("fill", ORANGE));
      out += name(vi ? 8 : 30, BLUE, vi ? "mẫu trắng phòng thí nghiệm" : "bench blank") + name(vi ? 196 : 172, BROWN, vi ? "mẫu trắng hiện trường" : "field blank") + name(vi ? 352 : 330, RED, vi ? "mẫu nước sông" : "sample");
      return out + text((X0 + X1) / 2, 278, vi ? "số đọc, µg/L" : "reading, µg/L");
    },
  };
})());
