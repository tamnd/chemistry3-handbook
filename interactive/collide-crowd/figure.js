/* P2, chapter 6: a crowd of hard discs that react, in three views: a flask with a coloured gas A, a flat box with 25
   discs of A and 25 of B, and the graph of A against the time. The box is one run of chbSim.collide.frames, the event-driven
   discs of sims/P2/collide: an A and a B that meet with the energy Ea or more along the line of centres become products.
   The flask and the smooth curve follow the rate law with the constant of collision theory for a large crowd. The accent
   is A in the three views; B is grey, and the products are hollow. The line behind a disc shows its way in the last 0.5 ps,
   and a ring shows a disc that reacted in the last 5 ps. The depth of the colour in the flask is in proportion to A; the
   gas is made up. Run 6 is close to the mean of many runs at each temperature. */
chbFigure("collide-crowd", (function () {
  var W = 400, H = 216, N = 25, ALL = 2 * N, SIDE = 8, SEED = 1921, RUN = 6;     // nm
  var END = 200, STEP = 0.5, NT = END / STEP + 1, ROW = 4 + 3 * ALL, HITS = 0, MET = 1, DONE = 2, LEFT = 3;
  var BX = 100, BY = 32, PX = 15.5, BOX = SIDE * PX, RAD = 0.2 * PX;           // the box of the discs
  var X0 = 254, X1 = 384, Y0 = 156, Y1 = 40;                                  // the graph

  function need(x, what) {
    if (x === null) throw new Error("the bundle P2 refuses " + what);
    return x;
  }
  var kept = {}, keys = [];
  function run(T, ea) {
    var key = T + "/" + ea;
    if (!kept[key]) {
      var k = need(chbSim.collide.k(ALL, SIDE, T, ea), "k");
      kept[key] = { k: k, share: k / need(chbSim.collide.k(ALL, SIDE, T, 0), "k"),
        f: need(chbSim.collide.frames(N, N, SIDE, T, ea, SEED, RUN, END, NT), "the crowd"),
        law: need(chbSim.collide.left(N, N, SIDE, k, END, NT), "the rate law") };
      keys.push(key);
      if (keys.length > 12) delete kept[keys.shift()];
    }
    return kept[key];
  }

  function X(t) { return X0 + (X1 - X0) * t / END; }
  function Y(a) { return Y0 - (Y0 - Y1) * a / N; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function disc(kind, x, y) {
    var at = ' cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '"';
    if (kind === 0) return '<circle class="fill-a"' + at + ' r="' + RAD + '"/>';
    var under = '<circle class="bg"' + at + ' r="' + RAD + '"/>';           // hides the line under a pale disc
    if (kind === 1) return under + '<circle fill="currentColor" fill-opacity="0.55"' + at + ' r="' + RAD + '"/>';
    return under + '<circle class="gone"' + at + ' r="' + (RAD - 0.4) + '"/>';
  }

  function ring(x, y) {
    return '<circle fill="none" stroke="currentColor" stroke-width="1.1" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="6.2"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = run(v.T, v.ea), at = Math.round(v.t / STEP) * ROW, met = r.f[at + MET], done = r.f[at + DONE];
      return { t: v.t, met: met, done: done, left: r.f[at + LEFT], share: 100 * r.share, k: r.k, law: r.law[at / ROW],
        say: v.t === 0 ? "start" : done === 0 ? "none" : done === N ? "all" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", r = run(v.T, v.ea), out = [], i, n = Math.round(v.t / STEP);
      var now = n * ROW + 4, before = Math.max(0, n - 1) * ROW + 4, old = Math.max(0, n - 10) * ROW + 4;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", 46, 18, vi ? "điều ta thấy" : "what you see"));
      out.push(text("lab", BX + BOX / 2, 18, vi ? "điều các hạt làm" : "what the particles do"));
      out.push(text("lab", 317, 18, vi ? "điều ta viết" : "what the symbols say"));

      // the flask: the colour of A
      var flask = "M39,42 L39,69 A33,33 0 1 0 53,69 L53,42 z";
      out.push('<path class="fill-grid" fill-opacity="0.45" d="' + flask + '"/>');
      out.push('<path class="fill-a" style="fill-opacity:' + t.f2(0.8 * m.law / N) + '" d="' + flask + '"/>');
      out.push('<path class="glass" d="M39,38 L39,69 A33,33 0 1 0 53,69 L53,38"/>');
      out.push('<rect class="gone" x="36.5" y="34" width="19" height="8" rx="2"/>');
      out.push(text("lab", 46, 154, t.num(v.T, 0) + " K"));

      // the box: it wraps around, so a disc at an edge shows on the two sides
      out.push('<svg x="' + BX + '" y="' + BY + '" width="' + BOX + '" height="' + BOX + '" viewBox="0 0 ' + BOX + " " + BOX + '">');
      for (i = 0; i < ALL; i++) {
        var x = r.f[now + 3 * i], y = r.f[now + 3 * i + 1], kind = r.f[now + 3 * i + 2];
        var dx = r.f[before + 3 * i] - x, dy = r.f[before + 3 * i + 1] - y;
        dx -= SIDE * Math.round(dx / SIDE);
        dy -= SIDE * Math.round(dy / SIDE);
        for (var sx = -1; sx <= 1; sx++) {
          for (var sy = -1; sy <= 1; sy++) {
            var px = (x + sx * SIDE) * PX, py = BOX - (y + sy * SIDE) * PX;
            if (px < -8 || px > BOX + 8 || py < -8 || py > BOX + 8) continue;
            if (n > 0) {
              out.push('<line class="muted" x1="' + px.toFixed(1) + '" y1="' + py.toFixed(1) + '" x2="' +
                (px + dx * PX).toFixed(1) + '" y2="' + (py - dy * PX).toFixed(1) + '"/>');
            }
            if (kind > 1 && r.f[old + 3 * i + 2] < 2) {
              out.push(ring(px, py));
            }
            out.push(disc(kind, px, py));
          }
        }
      }
      out.push("</svg>");
      out.push('<rect class="box" x="' + BX + '" y="' + BY + '" width="' + BOX + '" height="' + BOX + '" rx="1"/>');
      out.push(disc(0, 106, 171), text("num", 113, 174.5, "A", "start"));
      out.push(disc(1, 134, 171), text("num", 141, 174.5, "B", "start"));
      out.push(disc(2, 162, 171), text("num", 169, 174.5, vi ? "sản phẩm" : "product", "start"));
      out.push(ring(106, 188) + disc(2, 106, 188));
      out.push(text("num", 116, 191.5, vi ? "vừa phản ứng" : "reacted just now", "start"));

      // the graph: stairs for the box, a smooth curve for the flask
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 6) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 6) + '"/>');
      [0, 50, 100, 150, 200].forEach(function (x) {
        out.push('<line class="tick" x1="' + X(x) + '" y1="' + Y0 + '" x2="' + X(x) + '" y2="' + (Y0 + 4) + '"/>');
        out.push(text("num", X(x), Y0 + 15, x));
      });
      [0, 5, 10, 15, 20, 25].forEach(function (a) {
        out.push('<line class="tick" x1="' + (X0 - 4) + '" y1="' + Y(a) + '" x2="' + X0 + '" y2="' + Y(a) + '"/>');
        out.push(text("num", X0 - 6, Y(a) + 3.5, a, "end"));
      });
      out.push(text("num", X1 + 6, Y0 + 29, vi ? "thời gian (ps)" : "time (ps)", "end"));
      out.push(text("num", X0 + 5, Y1 - 5, vi ? "số đĩa A" : "discs of A", "start"));
      var stairs = [], law = [], last = N;
      for (i = 0; i < NT; i++) {
        var a = r.f[i * ROW + LEFT], xt = X(i * STEP).toFixed(2);
        if (a !== last) stairs.push(xt + "," + Y(last).toFixed(2));
        if (a !== last || i === 0 || i === NT - 1) stairs.push(xt + "," + Y(a).toFixed(2));
        if (i % 4 === 0) law.push(xt + "," + Y(r.law[i]).toFixed(2));
        last = a;
      }
      out.push('<polyline class="path" points="' + law.join(" ") + '"/>');
      out.push('<polyline fill="none" stroke="currentColor" stroke-width="1" stroke-opacity="0.7" stroke-linejoin="round" points="' + stairs.join(" ") + '"/>');
      out.push('<line class="ref" x1="' + t.f2(X(v.t)) + '" y1="' + Y0 + '" x2="' + t.f2(X(v.t)) + '" y2="' + Y1 + '"/>');
      out.push('<circle class="dot-a" cx="' + t.f2(X(v.t)) + '" cy="' + t.f2(Y(m.law)) + '" r="3.2"/>');
      out.push('<circle fill="currentColor" cx="' + t.f2(X(v.t)) + '" cy="' + t.f2(Y(m.left)) + '" r="2.4"/>');
      return out.join("");
    },
  };
})());
