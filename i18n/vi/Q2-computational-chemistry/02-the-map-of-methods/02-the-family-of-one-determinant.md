---
title: Họ một định thức
source: content/Q2-computational-chemistry/02-the-map-of-methods/02-the-family-of-one-determinant.md
source_hash: "4e99b2e3"
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở đáy bản đồ là phương pháp của Hartree và Fock, viết tắt là HF. Bạn đã biết nó từ Tập Q1: mọi electron nằm trong một định thức, mỗi electron ở trong một orbital của riêng nó, mỗi electron chịu đám mây trung bình của các electron khác (@def:scf-self-consistent). Tập Q1 đã đi quanh vòng tròn ấy bằng bút chì với hai electron. Bây giờ mười electron cùng đi vòng, và chúng ta canh đồng hồ.

## Mười lăm vòng cho nước {#sec:lev-rounds}

Chương trình `water` có đủ mọi thứ nó cần trong hai cái bảng ngắn. Một bảng giữ độ xen phủ, chuyển động và lực hút của các hạt nhân cho từng cặp trong bảy hàm của STO-3G. Bảng kia giữ 406 lực đẩy khác nhau $(ab\vert cd)$ giữa hai tích của các hàm. Một chương trình đã tính cả hai bảng ấy một lần. Sau đó thì không cần đến phân tử nữa, chỉ cần hai cái bảng.

::: figure fig:lev-loop {fig=q2-02-rounds-in-a-loop width=1}
Một vòng. Ma trận cho ra các orbital, các orbital cho ra một đám mây, và đám mây cho ra ma trận tiếp theo. Hai cái bảng bên trái không bao giờ thay đổi.
:::

@fig:lev-loop vẽ một vòng, còn đây là vòng ấy viết thành chương trình. Hàm này nhận một ma trận, tìm các orbital của nó và xếp hai electron vào mỗi orbital trong năm orbital thấp nhất. Đó là đám mây. Rồi nó dựng ma trận của đám mây ấy, và tính năng lượng của đám mây.

```go file=examples/Q2/water/water.go region=round
// Round goes once around: from a matrix to orbitals, to a cloud, to its energy
// and to the next matrix.
func (m *Molecule) Round(f Matrix) (float64, Matrix) {
    _, orbitals := Levels(f, m.Overlap)
    cloud := Cloud(orbitals, m.Pairs)
    next := m.Fock(cloud)
    energy := m.Repulsion
    for a := range cloud {
        for b := range cloud {
            energy += cloud[a][b] * (m.One[a][b] + next[a][b]) / 2
        }
    }
    return energy, next
}
```

Thừa số $\frac12$ trong tổng là một người quen cũ. Mỗi lực đẩy thuộc về hai electron và không được đếm hai lần (@law:scf-not-a-sum). Các hạt nhân cũng đẩy nhau, và con số ấy, 8,00237 $E_\mathrm{h}$, không bao giờ thay đổi.

Chính ma trận mới là phần tốn thời gian. Bốn vòng lặp lồng vào nhau, mỗi vòng cho một hàm trong $(ab\vert cd)$.

```go file=examples/Q2/water/water.go region=matrix
// Fock makes the matrix of one electron in the cloud of all of them.
func (m *Molecule) Fock(cloud Matrix) Matrix {
    n := len(cloud)
    f := square(n)
    for a := 0; a < n; a++ {
        for b := 0; b < n; b++ {
            f[a][b] = m.One[a][b]
            for c := 0; c < n; c++ {
                for d := 0; d < n; d++ {
                    f[a][b] += cloud[c][d] * (m.Push(a, b, c, d) - m.Push(a, c, b, d)/2)
                }
            }
        }
    }
    return f
}
```

`Push(a, b, c, d)` là điều mà một đám mây gây ra cho một electron, còn nửa của `Push(a, c, b, d)` là phần mà các spin giống nhau bớt đi được. Cả hai đều lấy con số của mình từ bảng.

Giờ thì đi vòng cho đến khi không còn gì thay đổi. Điểm khởi đầu là một phân tử trong đó không electron nào cảm thấy electron khác.

```go file=examples/Q2/water/water.go region=loop
// Settle goes around until two energies differ by less than stop. It gives
// the energy of the start (round 0) and after each round, and the last matrix.
func (m *Molecule) Settle(stop float64, most int) ([]float64, Matrix, error) {
    energy, f := m.Round(m.One) // at the start no electron feels another one
    energies := []float64{energy}
    for round := 1; round <= most; round++ {
        energy, f = m.Round(f)
        energies = append(energies, energy)
        if math.Abs(energy-energies[round-1]) < stop {
            return energies, f, nil
        }
    }
    return energies, f, fmt.Errorf("not at rest after %d rounds", most)
}
```

Toàn bộ chương trình nằm trong thư mục `examples/Q2/water` của kho mã của cuốn sách này. Từ thư mục `examples`, bạn khởi động nó bằng dòng đầu tiên, và nó in ra phần còn lại:

```text
$ go run ./Q2/cmd/02-water
round  energy in hartree  above the end in kJ/mol
    0         -73.285796               4348.57169
    1         -74.828125                299.18762
    2         -74.935488                 17.30711
    3         -74.941478                  1.58104
    4         -74.941972                  0.28338
    5         -74.942056                  0.06266
    6         -74.942074                  0.01446
    7         -74.942079                  0.00336
    8         -74.942080                  0.00078
    9         -74.942080                  0.00018
   10         -74.942080                  0.00004
   11         -74.942080                  0.00001
   12         -74.942080                  0.00000
   13         -74.942080                  0.00000
   14         -74.942080                  0.00000
   15         -74.942080                  0.00000
levels [-20.263 -1.210 -0.548 -0.437 -0.388 0.478 0.588]
```

::: example ex:lev-water-rounds (Nước trong STO-3G, từng vòng một)
*Mỗi vòng mang lại điều gì?*

*Khởi đầu.* Khi giữa các electron không có lực đẩy nào, tất cả đều ngồi quá sát hạt nhân oxygen. Năng lượng của đám mây này là −73,28580 $E_\mathrm{h}$, cao hơn điểm cuối 4349 kJ/mol. Không nhà hoá học nào gọi đó là nước.

*Những vòng đầu.* Một vòng đưa năng lượng đến −74,82813, và khoảng cách đến điểm cuối còn 299 kJ/mol. Vòng tiếp theo để lại 17,3, vòng sau nữa 1,6, rồi 0,28 kJ/mol. Lúc đầu, mỗi vòng chia phần còn lại cho hơn mười.

*Những vòng cuối.* Từ vòng 4 trở đi, mỗi vòng chia phần còn lại cho bốn đến năm. Sau mười lăm vòng, hai năng lượng liên tiếp khác nhau chưa đến $10^{-10}$ $E_\mathrm{h}$, và chương trình dừng ở −74,94208 $E_\mathrm{h}$.

*So sánh.* Trang của Crawford Programming Projects, nơi chúng tôi lấy hình dạng này, in ra −74,942079928192 $E_\mathrm{h}$ [@crawfordh2o2026]. Của chúng tôi là −74,9420799282.

*Những gì đã bỏ ra ngoài.* Tất cả những gì một bộ hàm tốt hơn và một phương pháp tốt hơn sẽ mang lại. Trong một bộ 201 hàm, HF đến được −76,067 $E_\mathrm{h}$ cho gần đúng hình dạng ấy. Các vòng chính xác đến mười chữ số cho một câu hỏi đã sai ngay ở chữ số thứ hai.
:::

::: figure fig:lev-rounds {fig=q2-02-rounds-of-water width=1 interactive=rounds-of-water}
Khoảng cách từ năng lượng đến điểm cuối sau mỗi vòng, trên một thang mà mỗi nấc xuống là một thừa số mười. Đường thẳng từ vòng 4 trở đi cho biết mỗi vòng lấy đi cùng một tỉ lệ của phần còn lại. HF/STO-3G, tính bằng chương trình của mục này.
:::

Một đường thẳng trên thang như vậy có nghĩa là lần nào cũng cùng một tỉ lệ. Nó còn cho bạn ước lượng thời gian còn lại. Nếu bốn vòng đã chia phần còn lại cho khoảng 350, thì bốn vòng tiếp theo cũng làm được như thế. Các chương trình lớn hơn trộn ma trận của vài vòng gần nhất, và nhờ vậy số vòng ít đi.

## Thời gian đi đâu mất? {#sec:lev-where-time}

Bảy hàm là một việc nhỏ. Việc ấy lớn lên nhanh đến đâu? Số tích phân khác nhau có được bằng cách đếm các cặp của những cặp.

::: example ex:lev-integrals (Có bao nhiêu tích phân?)
*Với $K$ hàm thì có bao nhiêu $(ab\vert cd)$ khác nhau?*

*Bước 1.* Tích $ab$ cũng là tích $ba$. Vậy có $P = K(K+1)/2$ tích khác nhau. Với $K = 7$ thì đó là 28.

*Bước 2.* Lực đẩy của hai tích không hỏi tích nào đứng trước. Vậy có $P(P+1)/2$ lực đẩy khác nhau. Với $P = 28$ thì đó là $28 \times 29/2 = 406$.

*Những bộ lớn hơn cho cùng phân tử ấy.* cc-pVDZ có 24 hàm và 45 150 tích phân, cc-pVTZ có 58 hàm và 1,46 triệu, còn cc-pVQZ có 115 hàm và 22,2 triệu.

*Kiểm tra.* Khi $K$ lớn, con số này tiến gần đến $K^4/8$. Với $K = 115$, công thức ấy cho 21,9 triệu, còn đếm chính xác thì được 22,2 triệu.

*Những gì đã bỏ ra ngoài.* Trong một phân tử dài, phần lớn các tích $ab$ là trống, vì hai hàm ở xa nhau. Các chương trình tốt bỏ qua chúng. Vì vậy một mạch dài tốn ít hơn con số này nói.
:::

Số hàm gấp đôi thì số tích phân gấp mười sáu. Đồng hồ có đồng ý không? Chúng tôi chạy HF cho phân tử nước trong những bộ hàm lớn nhỏ khác nhau. Một lần chạy mất 5,7 s với 58 hàm, 34 s với 115 hàm và 763 s với 201 hàm. Bước thứ nhất có luỹ thừa 2,6, bước thứ hai 5,6. Vậy chẳng bước nào là 4 cả. Một việc nhỏ dành nhiều thời gian cho những thứ khác. Còn bộ lớn nhất thì chứa những hàm có nhiều nút hơn, và mỗi con số trong các tích phân của chúng tốn công hơn. Phép đếm là một phỏng đoán ban đầu tốt, và đồng hồ có tiếng nói cuối cùng. @sec:lev-chains đo lại, với một bộ hàm và một phân tử lớn dần.

## Rẻ hơn nữa: con số thay cho tích phân {#sec:lev-semiempirical}

Nếu các tích phân tốn đến thế, sao không bỏ phần lớn chúng đi? Bạn vứt hết những tích phân trải trên nhiều hơn hai nguyên tử. Bạn thay những tích phân khác bằng các công thức ngắn, có những hằng số riêng cho từng nguyên tố, và chọn các hằng số ấy sao cho những phân tử đã biết ra kết quả tốt.

::: definition def:lev-semiempirical (Phương pháp bán thực nghiệm) {concept=semiempirical-method lean="none: một loại phương pháp"}
Một **phương pháp bán thực nghiệm** có dạng của một phương pháp một định thức, nhưng phần lớn các tích phân bị bỏ đi hoặc được thay bằng các công thức ngắn. Các hằng số trong những công thức ấy được khớp theo những phân tử đã biết.
:::

Phương pháp mà chúng tôi dùng là GFN2-xTB. Nó được làm ra cho cấu trúc và cho lực hút yếu giữa các phân tử, cho những hệ cỡ một nghìn nguyên tử, và các hằng số của nó đi đến tận nguyên tố radon [@bannwarth2019]. Giá của nó thấp đến mức Chương 7 có thể dùng nó cho hàng nghìn hình dạng. Rủi ro của nó cũng rõ ràng. Nó đã được khớp, và ở xa những phân tử dùng để khớp thì không ai hứa được điều gì.

## Những gì một định thức không bao giờ thấy {#sec:lev-not-seen}

Bạn có thể cho HF bao nhiêu hàm tuỳ thích. Có một điều nó sẽ không bao giờ tìm ra, vì trong bức tranh của nó không có chỗ cho điều ấy.

::: figure fig:lev-mean-cloud {fig=q2-02-mean-cloud-and-real-push width=1}
Bên trái là bức tranh của một định thức: một electron cảm thấy đám mây trung bình của electron kia, và đám mây không quan tâm electron ấy đang ở đâu. Bên phải là điều các electron thật sự làm: khi electron này ở bên trái, electron kia hay ở bên phải hơn.
:::

Hai electron tránh nhau ở từng khoảnh khắc (@fig:lev-mean-cloud). Trong đám mây trung bình, chúng chỉ tránh nhau theo nghĩa trung bình, nên chúng gặp nhau quá nhiều lần và năng lượng ra quá cao. Phần còn thiếu là năng lượng tương quan (@def:mis-correlation-energy), khoảng 1 đến 2 eV cho mỗi cặp (@sec:mis-count-pairs). Với một liên kết đang đứt, đó là một phần lớn của câu trả lời. Hai mục tiếp theo nói về hai con đường đi đến phần ấy.

Có những phân tử mà với chúng, một định thức không phải là bức tranh thô mà là bức tranh sai. Khi một liên kết bị kéo ra xa, hai định thức tốt ngang nhau, và phân tử cần cả hai.

::: law law:lev-one-determinant (Khi nào một định thức được phép mở đầu) {lean="none: một quy tắc làm việc tốt chứ không phải một mệnh đề toán học"}
Một phương pháp xuất phát từ một định thức được dùng khi có một định thức chiếm phần lớn nhất của câu trả lời, hơn hẳn mọi định thức khác. Điều này đúng với phần lớn các phân tử có các cặp đầy ở gần hình dạng của chính chúng. Nó không đúng với một liên kết bị kéo ra xa, với hai electron ngồi riêng và không cùng làm một liên kết nào, và với nhiều hợp chất của các kim loại từ scandium đến đồng.
:::

Bài tổng quan của Bursch và các đồng tác giả cũng cảnh báo như vậy cho các phiếm hàm, và nêu các kim loại của dãy thứ nhất là trường hợp phải để ý [@bursch2022]. Khoảng chênh nhỏ giữa mức đầy cao nhất và mức trống thấp nhất là dấu hiệu cho thấy bạn nên kiểm tra.

::: check chk:lev-missing
1. Trong năm điều ở @fig:lev-missing, một định thức chứa những điều nào?
2. Sau vòng 5, phần còn lại là 0,063 kJ/mol. Hai vòng sau đó nó còn khoảng bao nhiêu, nếu mỗi vòng chia nó cho 4,3?
3. Với 20 hàm thì có bao nhiêu tích phân khác nhau? Còn với 40 hàm? Con số tăng mấy lần?
:::

::: figure fig:lev-missing {fig=q2-02-check-what-is-missing width=0.95}
Dành cho câu 1 của @chk:lev-missing. Năm điều mà các electron làm. Những điều nào có trong một định thức?
:::
