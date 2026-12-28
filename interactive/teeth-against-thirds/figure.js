/* B2, chapter 11: a ring with teeth over three thirds, and the spring between them; see figure.yaml. */
chbFigure("teeth-against-thirds", (function () {
  var W = 440, H = 340, TURN = "#0F766E", ORANGE = "#D97706", PURPLE = "#86198F", QUIET = "#6B7280", BODY = "#475569", X = 112, X2 = 322, Y = 112;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function tint(hex, part) { return "fill:color-mix(in srgb, " + hex + " " + part + "%, var(--paper, #fff))"; }
  function text(x, y, s, anchor) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  // how many ATP are ready after n teeth; the small number is for the rounding of the computer
  function ready(n, teeth) { return Math.floor(3 * n / teeth + 1e-9); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var atp = ready(v.come, v.teeth), wound = 360 * v.come / v.teeth - 120 * atp, say;
      if (v.come === 0) say = "start";
      else if (v.come % v.teeth === 0) say = "whole";
      else say = atp > ready(v.come - 1, v.teeth) ? "third" : "wait";
      return { atp: atp, wound: Math.abs(wound) < 1e-9 ? 0 : wound, mean: v.teeth / 3, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', step = 360 / v.teeth, ring = step * v.come, shaft = 120 * m.atp;
      // an angle counts from the top, clockwise, as one sees it from outside
      function at(x, r, a) { a *= Math.PI / 180; return t.f2(x + r * Math.sin(a)) + " " + t.f2(Y - r * Math.cos(a)); }
      function disc(p, r, how) { p = p.split(" "); return '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="' + t.f2(r) + '" style="' + how + '"/>'; }
      function atp(x, y, r) {
        var a = [0, 120, 240].map(function (d) { d *= Math.PI / 180; return [x + r * Math.sin(d), y - r * Math.cos(d)]; }), s = '<path d="M' + a.map(function (q) { return t.f2(q[0]) + " " + t.f2(q[1]); }).join("L") + 'Z" style="stroke-width:1.5;' + tint(PURPLE, 15) + ";" + ink("stroke", PURPLE) + '"/>';
        a.forEach(function (q) { s += '<circle cx="' + t.f2(q[0]) + '" cy="' + t.f2(q[1]) + '" r="' + t.f2(r / 3) + '" style="stroke:none;' + ink("fill", PURPLE) + '"/>'; });
        return s;
      }
      out += text(X, 18, vi ? "cái vành, nhìn từ ngoài" : "the ring, from outside") + text(X2, 18, vi ? "cái đầu và cái trục" : "the head and the shaft");
      // the ring; the holder stands at its right side
      var far = 60, r = Math.min(20, 0.94 * far * Math.sin(Math.PI / v.teeth));
      out += '<rect x="' + (X + far - 4) + '" y="' + (Y - 34) + '" width="34" height="68" rx="6" style="stroke-width:1.8;' + tint(BODY, 16) + ";" + ink("stroke", BODY) + '"/>';
      for (k = 0; k < v.teeth; k++) {
        out += disc(at(X, far, ring + step * k), r, "stroke-width:2;" + tint(TURN, k ? 38 : 85) + ";" + ink("stroke", TURN));
      }
      out += '<path d="M' + X + " " + Y + "L" + at(X, far - r, ring) + '" style="fill:none;stroke-width:3;' + ink("stroke", TURN) + '"/>' + disc(X + " " + Y, 5, "stroke:none;" + ink("fill", TURN));
      // the head in three thirds; the shaft waits where the last full third ended
      out += '<circle cx="' + X2 + '" cy="' + Y + '" r="74" style="stroke-width:2;' + tint(BODY, 12) + ";" + ink("stroke", BODY) + '"/>';
      for (k = 0; k < 3; k++) out += '<path d="M' + X2 + " " + Y + "L" + at(X2, 74, 120 * k) + '" style="fill:none;stroke-width:1.5;stroke-dasharray:4 4;' + ink("stroke", BODY) + '"/>';
      if (m.wound > 0) {
        out += '<path d="M' + X2 + " " + Y + "L" + at(X2, 44, shaft) + "A44 44 0 0 1 " + at(X2, 44, ring) + 'Z" style="stroke:none;fill-opacity:0.55;' + tint(ORANGE, 55) + '"/>';
        out += '<path d="M' + X2 + " " + Y + "L" + at(X2, 64, ring) + '" style="fill:none;stroke-width:2.5;stroke-dasharray:2 4;stroke-linecap:round;' + ink("stroke", TURN) + '"/>';
      }
      out += '<path d="M' + X2 + " " + Y + "L" + at(X2, 56, shaft) + '" style="fill:none;stroke-width:9;stroke-linecap:round;' + ink("stroke", TURN) + '"/>' + disc(X2 + " " + Y, 9, "stroke:none;" + ink("fill", TURN));
      // the row of H+ that have come: one field for one tooth
      var x0 = 28, w = 16, y = 246;
      for (k = 0; k < 24; k++) {
        out += '<rect x="' + (x0 + w * k) + '" y="' + y + '" width="' + w + '" height="24" style="stroke-width:1.2;' + (k < v.come ? tint(TURN, [30, 62, 85][ready(k, v.teeth) % 3]) : "fill:none") + ";" + ink("stroke", TURN) + '"/>';
        if (k < v.come && ready(k + 1, v.teeth) > ready(k, v.teeth)) out += atp(x0 + w * (k + 1) - 5, y - 18, 8);
      }
      for (k = 1; k * v.teeth / 3 <= 24 + 1e-9; k++) out += '<path d="M' + t.f2(x0 + w * k * v.teeth / 3) + " " + (y + 27) + 'v10" style="fill:none;stroke-width:2;' + ink("stroke", PURPLE) + '"/>';
      return out + text(x0, 304, vi ? "mỗi ô: một H⁺, một răng" : "one field: one H⁺, one tooth", "start") + text(x0, 324, vi ? "mỗi vạch: đủ một phần ba vòng" : "one mark: a third of a turn is full", "start");
    }
  };
})());
