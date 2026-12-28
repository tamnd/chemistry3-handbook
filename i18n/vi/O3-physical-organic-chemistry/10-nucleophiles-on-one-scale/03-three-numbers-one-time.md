---
title: Ba con số, một thời gian
source: content/O3-physical-organic-chemistry/10-nucleophiles-on-one-scale/03-three-numbers-one-time.md
source_hash: d30baf6a
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ hãy để phương trình làm việc. Bạn có hai cái thang, và bạn muốn biết khi nào chuông reo.

## Đọc tấm bảng treo tường {#sec:may-wall}

::: figure fig:may-wall {fig=o3-10-wall-chart width=1}
Bản sao nhỏ của chúng tôi cho ý tưởng của tấm bảng, với các chất và các cation của chương này. Hai cái thang chạy ngược chiều nhau. Chỗ nào một đường thẳng nằm ngang nối được hai bên thì ở đó $N + E = 0$, và hằng số là 1 L/(mol s).
:::

Trên bảng của nhóm nghiên cứu, hai cái thang được xếp sao cho một đường nằm ngang có nghĩa là $N + E = 0$. Trong @fig:may-wall, chúng tôi làm như thế với vài mục của mình. Một chất đứng *cao hơn* cation ở phía bên kia thì nhanh, và chất đứng thấp hơn thì chậm. Nhưng chậm là chậm đến đâu? Hãy lấy một cặp có tổng là −5.

::: example ex:may-minus-five (Tổng −5 nghĩa là gì?)
*Một cặp có $N + E = -5$ và $s_\mathrm{N} = 1$. Chất tham gia có 1 mol/L. Chu kì bán huỷ của cation dài bao lâu?*

*Lời giải.* $\lg k = -5$, nên $k = 10^{-5}$ L/(mol s). Với 1 mol/L, hằng số bậc một là $10^{-5}$ s⁻¹, và chu kì bán huỷ là $0{,}693/10^{-5} = 69\,300$ s. Đó là 19 giờ.

*Kiểm tra.* Một ngày có 86 400 s, và $\lg$ của số ấy vào khoảng 5. Vậy "$\lg k = -5$" và "khoảng một ngày" là cùng một câu.
:::

Vậy tổng −5 là một ranh giới tốt cho một người kiên nhẫn có một cái bình. Dưới mức ấy, người ta phải đợi nhiều ngày, hoặc phải làm ấm bình. (Phương trình chỉ dành cho 20 °C.)

::: figure fig:may-times {fig=o3-10-times-you-know width=1}
Một hằng số có nghĩa là bao lâu, khi chất tham gia có 1 mol/L. Từ tuổi của Trái Đất đến một giây là mười bảy luỹ thừa của mười, và từ đó lên đến giới hạn tốc độ của một chất lỏng là thêm mười nữa.
:::

Hãy ghi nhớ ba trạm trên @fig:may-times. Ở $\lg k = 0$, chu kì bán huỷ khoảng một giây. Ở −5, nó chiếm phần lớn một ngày. Ở −7,7, nó là một năm. Còn "không bao giờ"? Một chu kì bán huỷ 4,54 tỉ năm, tuổi của Trái Đất [@usgsage2007], cần $\lg k = -17{,}3$.

## Một alkene, ba câu trả lời {#sec:may-styrene}

::: example ex:may-styrene (Styrene ngay lập tức, sắp và ngày mai)
*Trong dichloromethane, styrene có $N = 0{,}78$ và $s_\mathrm{N} = 0{,}95$. Nó làm gì với các cation có hai nhóm methylphenyl ($E = 3{,}63$), hai nhóm methoxyphenyl ($E = 0$) và hai nhóm morpholinophenyl ($E = -5{,}53$)?*

*Lời giải.* Với @eq:may:

- $0{,}95 \times 4{,}41 = 4{,}19$, nên $k = 1{,}5 \times 10^{4}$ L/(mol s), và với 1 mol/L thì một nửa đã mất sau 45 µs;
- $0{,}95 \times 0{,}78 = 0{,}74$, nên $k = 5{,}5$ L/(mol s), và một nửa đã mất sau 0,13 s;
- $0{,}95 \times (-4{,}75) = -4{,}51$, nên $k = 3{,}1 \times 10^{-5}$ L/(mol s), và một nửa đã mất sau 6,3 giờ.

*Kiểm tra.* Từ cation đầu đến cation cuối, $E$ giảm 9,16, nên $\lg k$ phải giảm $0{,}95 \times 9{,}16 = 8{,}70$. Và $4{,}19 + 4{,}51 = 8{,}70$.
:::

Cùng một phân tử mà lúc thì nhanh như chớp, lúc thì nhanh nhẹn, lúc thì ngái ngủ. Styrene có phải là một tác nhân nucleophile tốt không? Câu hỏi ấy không có câu trả lời. Nó chỉ thành câu hỏi khi bạn thêm: *với ai?*

::: figure fig:may-styrene {fig=o3-10-styrene-with-three-cations width=1}
Một đường thẳng, ba điểm, chín luỹ thừa của mười.
:::

::: example ex:may-amine (Một amine trong nước)
*Propan-1-amine trong nước bắt cation có hai nhóm diphenylaminophenyl ($E = -4{,}72$) nhanh đến đâu, và cation có hai nhóm morpholinophenyl thì sao?*

*Lời giải.* $0{,}56 \times (13{,}33 - 4{,}72) = 4{,}82$ và $0{,}56 \times (13{,}33 - 5{,}53) = 4{,}37$. Vậy $k$ là $6{,}6 \times 10^{4}$ và $2{,}3 \times 10^{4}$ L/(mol s).

*Kiểm tra.* Hãy so với styrene và chính cation điềm tĩnh ấy, $3{,}1 \times 10^{-5}$. Amine thắng gần $10^{9}$ lần. Trong @fig:may-lines, hai đường cách nhau 8,9 đơn vị ở $E = -5{,}53$, và con số ấy khớp.
:::

## Thử mọi cặp {#sec:may-pairs}

::: figure fig:may-pick {fig=o3-10-pick-a-pair width=1 interactive=pick-a-pair}
Mọi cặp của sáu cation và bảy chất, với chu kì bán huỷ của cation. Chất nào không tự nó là dung môi thì có 1 mol/L. Trên trang web, bạn chọn một cặp và đọc được cả hằng số. Các con số dự đoán một hằng số tốc độ trong một dung dịch loãng trong phòng thí nghiệm. Chúng không nói một hỗn hợp có an toàn hay không.
:::

Trước khi nhìn @fig:may-pick, hãy đoán. Cặp nào trong danh sách chậm nhất? Nó mất bao lâu, một tuần hay một thế kỉ? Rồi hãy nhìn. Và hãy nhớ dòng chữ dưới hình: một con số nhỏ không phải là một lời cho phép. "Không bao giờ" nói về tốc độ, không bao giờ nói về nguy hiểm, và không ai được vì những con số như thế mà trộn các chất tẩy rửa hay các sản phẩm khác trong nhà.

## Hai chất, một cation {#sec:may-race}

Trong một cái bình thật, hầu như không bao giờ một cation chỉ gặp một chất. Còn có dung môi nữa. Ai được cation?

::: example ex:may-solvent-as-partner (Dung môi là chất tham gia)
*Ethanol 80 % có $N = 6{,}68$ và $s_\mathrm{N} = 0{,}85$. Các cation có $E = 0$ và $E = -4{,}72$ sống bao lâu trong đó?*

*Lời giải.* $0{,}85 \times 6{,}68 = 5{,}68$, nên $k = 4{,}8 \times 10^{5}$ s⁻¹, và chu kì bán huỷ là 1,5 µs. Với cation kia, $0{,}85 \times 1{,}96 = 1{,}67$, nên $k = 46$ s⁻¹, và chu kì bán huỷ là 15 ms.

*Kiểm tra.* Đơn vị cho bạn biết ở đây có điều gì đó khác. Không thể làm dung môi loãng đi hay đặc lên, nên nồng độ của nó nằm sẵn trong hằng số, và $k$ là của bậc một.
:::

Bây giờ hãy cho ion chloride vào chất lỏng. Chúng bắt cation có $E = 0$ với $k = 10^{7{,}80} = 6{,}3 \times 10^{7}$ L/(mol s). (Độ dốc của chloride chỉ là một ước lượng, nên hằng số này kém chắc chắn hơn các hằng số ở trên. @sec:may-chloride nói vì sao.) Điều gì quyết định giữa hai chất? Đó là *tốc độ*, tức là hằng số nhân với lượng chất.

::: figure fig:may-race {fig=o3-10-who-wins-the-cation width=1}
Phần của cation có $E = 0$ mà chloride bắt được trong ethanol 80 %, theo nồng độ của nó. Dung môi được phần còn lại. Ở 0,0076 mol/L, hai bên chia đều.
:::

Với 0,010 mol/L chloride, ion bị chloride bắt với $6{,}3 \times 10^{5}$ s⁻¹ và bị dung môi bắt với $4{,}8 \times 10^{5}$ s⁻¹. Vậy chloride được 57 phần trăm. Với lượng gấp mười, nó được 93 phần trăm.

Hãy nghĩ xem điều này có nghĩa gì với một chloride tự rời ra thành đúng cation này và một ion chloride (@def:sub-sn1). Trong bình càng có nhiều ion chloride, cation càng hay bị đưa trở lại thành chất đầu, và cả phản ứng trông càng chậm. Chương 11 dùng điều này làm một cái bẫy: nếu thêm chloride mà phản ứng chậm đi thì đã có một cation tự do.

::: figure fig:may-check-times {fig=o3-10-check-at-once-or-never width=1}
Bốn cặp và các con số của chúng, cho @chk:may-times.
:::

::: check chk:may-times
1. Hãy đặt mỗi cặp của @fig:may-check-times vào một trong ba ngăn kéo *ngay lập tức* (dưới một giây), *trước ngày mai* và *năm nay thì không*. Chất tham gia có 1 mol/L.
2. Trong bốn cặp, bạn sẽ thử cặp nào với một cái bình ấm?
3. Trong @fig:may-race, cần bao nhiêu chloride để nó bắt được 99 phần trăm?
4. Vì sao so trực tiếp $4{,}8 \times 10^{5}$ s⁻¹ với $6{,}3 \times 10^{7}$ L/(mol s) là sai?
:::
