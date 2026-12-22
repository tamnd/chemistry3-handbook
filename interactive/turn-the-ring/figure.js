/* F4, chapter 10: a ring with two groups that turns on the page. The numbers are in figure.yaml. The still twin is
   figs/F4/f4-10-turn-the-ring.py. */
chbFigure("turn-the-ring", (function () {
  var W = 400, H = 230, X = 130, Y = 112, R = 52, COUNT = "#B45309", MARK = "#0F6868";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function at(k, r) { var a = (-90 + 60 * k) * Math.PI / 180; return [X + r * Math.cos(a), Y + r * Math.sin(a)]; }
  function line(p, q, more) {
    return '<line class="axis" stroke-width="1.6" ' + (more || "") + ' x1="' + p[0].toFixed(1) + '" y1="' + p[1].toFixed(1) + '" x2="' + q[0].toFixed(1) + '" y2="' + q[1].toFixed(1) + '"/>';
  }
  function toward(p, q, s) { return [p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { angle: 60 * v.t, steps: v.p - 1, say: ["two", "three", "four"][v.p - 2] }; },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, p, q, mid = [X, Y];
      for (k = 0; k < 6; k++) {
        p = at(k + v.t, R); q = at(k + 1 + v.t, R);
        out.push(line(p, q));
        if (k % 2 === 0) out.push(line(toward(toward(p, mid, 0.17), q, 0.06), toward(toward(q, mid, 0.17), p, 0.06)));
      }
      for (k = 0; k < 6; k++) {
        var on = k === 0 || k === v.p - 1, c = at(k + v.t, 0.6 * R);
        if (on) {
          out.push(line(at(k + v.t, R), at(k + v.t, R + 24)));
          p = at(k + v.t, R + 38);
          out.push('<text class="lab" text-anchor="middle" x="' + p[0].toFixed(1) + '" y="' + (p[1] + 4.5).toFixed(1) + '">CH₃</text>');
        }
        out.push('<text class="num" text-anchor="middle" ' + (on ? "font-weight=\"700\" " + ink("fill", COUNT) : 'opacity="0.6"') + ' x="' + c[0].toFixed(1) + '" y="' + (c[1] + 4).toFixed(1) + '">' + (k + 1) + "</text>");
      }
      // the corner of the paper that stays
      out.push('<text class="lab" x="258" y="66">' + (t.lang === "vi" ? "tên" : "name") + "</text>");
      out.push('<text class="lab" font-weight="700" ' + ink("fill", MARK) + ' x="258" y="92">1,' + v.p + "-dimethyl-</text>");
      out.push('<text class="lab" font-weight="700" ' + ink("fill", MARK) + ' x="258" y="112">benzene</text>');
      out.push('<text class="lab" x="258" y="144">' + ["ortho", "meta", "para"][v.p - 2] + "</text>");
      return out.join("");
    },
  };
})());
