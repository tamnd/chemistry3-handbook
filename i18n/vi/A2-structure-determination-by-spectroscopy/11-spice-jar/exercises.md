---
title: Bài tập
source: content/A2-structure-determination-by-spectroscopy/11-spice-jar/exercises.md
source_hash: 19ad4e98
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một hình vẽ, hoặc những con số của người khác. Ba sao có thể mất cả một buổi tối, và mỗi bài ấy có một gợi ý trong phần lời giải. Mọi tờ phổ đều là số liệu, và những danh sách chưa ai đo thì được ghi là tự đặt. Không bài nào yêu cầu bạn mua, mở hay ngửi một chất.

## Những bước đầu tiên

::: exercise exr:noe-patterns {level=1 kind=data}
Bốn vòng benzene có các tín hiệu sau đây. (Các danh sách là tự đặt.)

- A: 7,21 (d, 2,2 Hz, 1H), 7,05 (dd, 8,3 và 2,2 Hz, 1H), 6,76 (d, 8,3 Hz, 1H)
- B: 7,12 (d, 8,0 Hz, 2H), 6,81 (d, 8,0 Hz, 2H)
- C: 6,94 (s, 1H), 6,71 (s, 1H), 6,63 (s, 1H)
- D: 7,10 (t, 7,9 Hz, 1H), 6,88 (d, 7,9 Hz, 1H), 6,74 (d, 7,9 Hz, 1H)

1. Mỗi vòng có bao nhiêu nhóm?
2. Với các vòng có ba nhóm: bao nhiêu tín hiệu có bước lớn, và đó là kiểu nào?
3. Trong A, nguyên tử hydrogen nào đứng một mình? Nguyên tử nào sát bên một láng giềng *và* ở vị trí meta với nguyên tử đứng một mình?
:::

::: exercise exr:noe-two-drawings {level=1 kind=context views=true}
@fig:noe-two-drawings có ba hình vẽ: J, K và L. Hai trong số đó là một chất.

1. *Nhìn.* Trong J, trong K và trong L, nhóm nào đối diện với OH?
2. *Hình dung.* Trong đầu, hãy lật úp L như một chiếc bánh xèo. Nhóm propan-2-yl đi đâu?
3. *Viết.* Viết một hàng cho mỗi hình vẽ, từ OH đi quanh vòng, theo cả hai chiều. Hai hình nào giống nhau?
4. Hai chất ấy có số nào trong @fig:noe-ten-ways?
:::

::: figure fig:noe-two-drawings {fig=a2-11-problem-two-drawings width=1}
Cho @exr:noe-two-drawings. Ba hình vẽ, và hai chất.
:::

::: exercise exr:noe-shares-of-two {level=1 kind=computation}
Một ống có hai chất, X và Y, và không có gì khác. Vạch đôi của hai nhóm $\ce{CH3}$ trong một nhóm propan-2-yl của X có diện tích 5,10, cho 6H. Vạch $\ce{CH3}$ của Y có diện tích 0,90, cho 3H. (Các con số là tự đặt.)

1. Tính diện tích cho một nguyên tử hydrogen của X và của Y.
2. Các phần tính theo số phân tử là bao nhiêu?
3. X có khối lượng mol $\qty{150.22}{g/mol}$ và Y có $\qty{134.22}{g/mol}$. Các phần khối lượng là bao nhiêu?
4. Một người bạn chia 5,10 cho 6,00 và nói 85 phần trăm. Bạn ấy đã quên gì?
:::

## Hai ý cùng một lúc

::: exercise exr:noe-two-alike {level=2 kind=computation}
Hai trong ba nhóm trên một vòng thuộc cùng một loại, chẳng hạn hai nhóm $\ce{CH3}$ và một OH.

1. Hãy đi qua ba kiểu và xếp chỗ cho khách, như trong @ex:noe-ten. Có bao nhiêu chất?
2. Có người tính: 6 chỗ cho OH, rồi 10 cặp chỗ cho hai nhóm $\ce{CH3}$, thành 60 hình vẽ, và $60/12 = 5$. Đó không phải là con số của bạn. Hãy tìm một hình vẽ có ít hơn mười hai hình sinh đôi, và nói nó đặc biệt ở chỗ nào.
3. Cả sáu chất có công thức $\ce{C8H10O}$. Bao nhiêu chất có kiểu 1, 2, 4?
:::

::: exercise exr:noe-one-constant {level=2 kind=data}
Một cái lọ khác, một tinh dầu khác, vẫn $\ce{C10H14O}$ với một OH, một nhóm $\ce{CH3}$ và một nhóm propan-2-yl trên một vòng. Các tín hiệu của vòng là 7,03 (d, 7,7 Hz, 1H), 7,00 (d, 7,7 Hz, 1H) và 6,85 (t, 7,7 Hz, 1H). (Tự đặt cho trang này.)

1. Cả ba tín hiệu có cùng một hằng số. Đó là kiểu nào, và nguyên tử hydrogen nào là vạch ba?
2. Những nghi phạm nào của @fig:noe-ten-ways còn lại?
3. Trên bản đồ HMBC, proton của OH có ba đốm, và không nguyên tử carbon nào trong ba nguyên tử ấy mang hydrogen. Bây giờ còn lại ai?
4. Trong nghi phạm nào của ba nghi phạm, bên cạnh OH có một nguyên tử carbon mang hydrogen?
:::

::: exercise exr:noe-two-methyls {level=2 kind=context views=true}
@fig:noe-dimethyl có ba phenol, mỗi phenol có hai nhóm $\ce{CH3}$.

1. *Nhìn.* Cả ba có cùng một kiểu vòng. Kiểu nào? Vậy những cái lược cho bạn biết gì?
2. *Hình dung.* Ở mỗi chất, giữa hai nhóm $\ce{CH3}$ có bao nhiêu chỗ trên vòng? Ở chất nào chúng đứng cạnh nhau?
3. *Viết.* Trong các mô hình, khoảng cách trung bình giữa các nguyên tử hydrogen của hai nhóm $\ce{CH3}$ là 3,1 Å; 5,7 Å và 6,8 Å. Số nào của chất nào? Hãy tính ba hiệu ứng, với 100 cho một cặp ở 2,45 Å.
4. Bạn bắt một vạch $\ce{CH3}$ im lặng, và vạch kia cao lên. Ai bị gạch bỏ?
5. Trong một ống khác, không có gì cao lên. Ai bị gạch bỏ?
:::

::: figure fig:noe-dimethyl {fig=a2-11-problem-dimethyl width=1}
Cho @exr:noe-two-methyls. 2,4-, 2,5- và 3,4-Dimethylphenol.
:::

::: exercise exr:noe-cis-or-trans {level=2 kind=context}
But-2-enoic acid là $\ce{CH3-CH=CH-CO2H}$. Nó tồn tại ở dạng (*E*) và dạng (*Z*). Trong các mô hình, nhóm $\ce{CH3}$ cách nguyên tử hydrogen trên carbon 2 là 2,9 Å ở một dạng, và 4,0 Å ở dạng kia (khoảng cách trung bình).

1. Hãy vẽ cả hai. Ở dạng nào nhóm $\ce{CH3}$ ở cùng phía với nguyên tử hydrogen trên carbon 2?
2. Bạn bắt vạch $\ce{CH3}$ im lặng. Hiệu ứng lên nguyên tử hydrogen này ở dạng này lớn gấp bao nhiêu lần ở dạng kia?
3. Với câu hỏi này có một nhân chứng nhanh hơn, là cái lược của hai nguyên tử hydrogen trên $\ce{C=C}$ (Chương 8). Ống A có 15,5 Hz giữa chúng, và ống B có 11,4 Hz (giá trị làm tròn có độ lớn thường gặp, không đo cho trang này). Ống nào là dạng nào?
4. Bây giờ hãy nhìn @fig:noe-cis-trans-ring. Trên một vòng ba cạnh, các hằng số của hai dạng thường gần nhau. Bạn sẽ hỏi cặp nguyên tử hydrogen nào bằng NOE, và bạn dự đoán hiệu ứng lớn hơn ở dạng nào?
:::

::: figure fig:noe-cis-trans-ring {fig=a2-11-problem-cis-trans-ring width=1}
Cho @exr:noe-cis-or-trans. 2-Methylcyclopropane-1-carboxylic acid, với hai nhóm ở cùng một phía của vòng và ở hai phía. Khoảng cách trung bình từ nhóm $\ce{CH3}$ đến nguyên tử hydrogen trên carbon 1 được tính từ các mô hình.
:::

::: exercise exr:noe-mixture-or-not {level=2 kind=data}
Ba ống có hai vạch của nhóm $\ce{CH3}$ trên vòng, lần nào cũng ở 2,30 và 2,21 ppm. (Danh sách tự đặt; diện tích trong ngoặc.)

| Ống | Các vạch $\ce{CH3}$ | Các tín hiệu trên vòng |
| --- | --- | --- |
| 1 | 2,30 (3,0), 2,21 (3,0) | 7,02 (1,0), 6,71 (1,0), 6,60 (1,0) |
| 2 | 2,30 (3,0), 2,21 (1,5) | 7,10 (1,0), 7,03 (0,5), 6,74 (1,0), 6,72 (0,5), 6,65 (0,5), 6,58 (1,0) |
| 3 | 2,30 (3,0), 2,21 (3,0) | 7,10 (1,0), 7,03 (1,0), 6,74 (1,0), 6,72 (1,0), 6,65 (1,0), 6,58 (1,0) |

1. Ống nào có một chất với hai nhóm $\ce{CH3}$ trên cùng một vòng?
2. Ống nào có hỗn hợp? Hãy tính các phần.
3. Ống 3 hợp với một hỗn hợp có các phần bằng nhau. Nó còn hợp với một điều khác. Điều gì?
4. Hãy nêu hai thí nghiệm quyết định được về ống 3, và nói bạn sẽ thấy gì.
:::

::: exercise exr:noe-strike-out-spot {level=2 kind=data}
**Gạch bỏ: một đốm loại được nghi phạm.** Cái lọ thứ hai từ cùng tiệm ấy. Tinh dầu lại là $\ce{C10H14O}$, với cùng ba nhóm trên một vòng. Những cái lược đã được đọc, và đó là kiểu 1, 2, 4. Danh sách của bản đồ HMBC là tự đặt cho trang này. Nguyên tử hydrogen đứng một mình trên vòng gọi là c. (Các con số là độ chuyển dịch của các nguyên tử carbon: 151 mang OH, 21 là nhóm $\ce{CH3}$ và 27 là CH của nhóm propan-2-yl.)

- CH của nhóm propan-2-yl có một đốm cao ở 151;
- nhóm $\ce{CH3}$ không có đốm nào ở 151;
- c có các đốm cao ở 151, ở 21 *và* ở 27.

| Nghi phạm | Bị loại vì ... | Còn ở đây |
| --- | --- | --- |
| 5 | | |
| 6 | | |
| 7 | | |
| 8 | | |
| 9 | | |
| 10 | | |

1. Hãy điền vào bảng. Dùng đốm thứ nhất trước.
2. Hai nghi phạm sống sót sau đốm thứ nhất. Trong mỗi nghi phạm, hãy đếm số liên kết từ c đến các nguyên tử carbon của cả hai nhóm. Nghi phạm nào bị loại, và vì đốm nào?
3. Đốm *vắng mặt* ở dòng thứ hai có gạch bỏ được ai mà trước đó chưa bị gạch không?
4. Đó có phải là cỏ xạ hương không?
:::

::: exercise exr:noe-distance {level=2 kind=computation}
Bạn bắt một vạch của một phân tử nhỏ im lặng. Hai tín hiệu khác cao lên, 8,0 phần trăm và 2,5 phần trăm. Tín hiệu thứ nhất thuộc về một cặp đã biết khoảng cách, 2,45 Å. (Các con số là tự đặt.)

1. Hãy tính khoảng cách thứ hai.
2. Hiệu ứng nhỏ có sai số 0,8 phần trăm. Hãy tính khoảng cách cho 1,7 và cho 3,3 phần trăm. Sai số của khoảng cách lớn bao nhiêu?
3. Trên tờ phổ này, một hiệu ứng 0,5 phần trăm thì bạn đã thấy được. Tín hiệu thứ ba không cho thấy gì. Khoảng cách của nó ít nhất là bao nhiêu, nếu chỉ khoảng cách mới đáng kể?
4. Vì sao câu cuối cần đến chữ "nếu"?
:::

## Cho một buổi tối dài

::: exercise exr:noe-four-groups {level=3 kind=derivation}
Bốn nhóm khác nhau ngồi trên một vòng benzene, W, X, Y và Z.

1. Với sáu đỉnh có đánh số thì có bao nhiêu hình vẽ?
2. Hãy chứng tỏ rằng mỗi chất có đúng mười hai hình trong số đó, và tính số chất. Vì sao ở đây không có ngoại lệ như trong @exr:noe-two-alike?
3. Hãy kiểm tra con số bằng một cách thứ hai. Có hai đỉnh trống. Chúng có thể sát bên nhau, cách nhau một chỗ hoặc đối nhau. Hãy đếm số chất cho từng trường hợp.
4. @fig:noe-ring-of-four có hai tín hiệu của vòng cho mỗi trường hợp trong ba trường hợp. Hình nào là trường hợp nào?
5. Một ống cho thấy hai vạch đôi với 2,0 Hz. Bạn còn lại bao nhiêu nghi phạm?
:::

::: figure fig:noe-ring-of-four {fig=a2-11-problem-ring-of-four width=1}
Cho @exr:noe-four-groups. Hai nguyên tử hydrogen của một vòng có bốn nhóm khác nhau, trong ba trường hợp. Tính ở 500 MHz với các bước 8, 2 và 0 Hz; các độ chuyển dịch là tự đặt.
:::

::: exercise exr:noe-smallest-share {level=3 kind=estimation}
Một chất thứ hai có thể ít đến đâu mà bạn vẫn còn thấy nó? Hãy lấy nhiễu của @fig:noe-hidden: độ phân tán 0,25 khi vạch $\ce{CH3}$ của chất thứ nhất có chiều cao 100. Ba lần độ phân tán thì tính là thấy được. Mọi vạch rộng như nhau.

1. Bằng vạch $\ce{CH3}$, với 3H trong một vạch, bạn thấy được phần nào?
2. Có người chỉ nhìn vạch bảy của nhóm CH. Nó là 1H, và vạch cao nhất của nó có 20 trong 64 phần. Với chất *thứ nhất*, vạch này cao bao nhiêu? Bằng nó, bạn thấy được phần nào của chất thứ hai?
3. Bạn đo lâu gấp 16 lần. So với tín hiệu, nhiễu giảm theo căn bậc hai của thời gian. Bây giờ bằng vạch $\ce{CH3}$ bạn thấy được phần nào?
4. Mỗi vạch $\ce{CH3}$ có hai vạch đi kèm với 0,55 phần trăm, do $\ce{^{13}C}$. Làm sao bạn vẫn phân biệt được chúng với một chất thứ hai có 0,4 phần trăm?
5. Bạn bỏ sót bao nhiêu phân tử khi bỏ sót 0,2 phần trăm? Hãy lấy một ống có $\qty{0.06}{mmol}$ chất thứ nhất.
:::

::: exercise exr:noe-three-in-a-jar {level=3 kind=data}
Trong một tinh dầu thật có nhiều hơn một vị khách. @fig:noe-spice-mix có một ống với thymol, carvacrol và 1-methyl-4-(propan-2-yl)benzene, còn gọi là *p*-cymene. Các diện tích, cùng độ chuyển dịch của thymol và *p*-cymene, là do chúng tôi đặt ra cho bài này.

| Tín hiệu, ppm | Diện tích | Thuộc về |
| --- | --- | --- |
| 3,20 (sept) | 2,00 | CH của thymol |
| 2,80 đến 2,90 (hai vạch bảy chồng lên nhau) | 0,80 | ? |
| 2,32 (s) | 1,20 | ? |
| 2,28 (s) | 6,00 | $\ce{CH3}$ của thymol |
| 2,21 (s) | 1,20 | $\ce{CH3}$ của carvacrol |

1. Bao nhiêu trong diện tích 0,80 thuộc về carvacrol? Hãy dùng một vạch khác.
2. Phần còn lại thuộc về *p*-cymene. Hãy kiểm tra bằng vạch ở 2,32.
3. Hãy tính các phần của ba chất theo số phân tử.
4. Diện tích của mọi nguyên tử hydrogen trên các vòng phải lớn bao nhiêu? (*p*-Cymene có bốn nguyên tử như vậy.)
5. Hãy tính các phần khối lượng. Thymol và carvacrol có 150,22, *p*-cymene có $\qty{134.22}{g/mol}$.
6. Các vạch đôi của các nhóm propan-2-yl ở 1,2 ppm có làm được cùng việc này không?
:::

::: figure fig:noe-spice-mix {fig=a2-11-problem-spice-mix width=1}
Cho @exr:noe-three-in-a-jar. Tính ở 500 MHz. Các độ chuyển dịch của carvacrol là của bản ghi; mọi độ chuyển dịch khác và mọi diện tích là đặt ra cho bài này.
:::

::: exercise exr:noe-mean {level=3 kind=derivation}
Một proton quay nhanh giữa hai chỗ. Trong một phần $p$ của thời gian, nó cách một proton khác khoảng $r_1$, và trong phần còn lại là $r_2$. Hiệu ứng đi theo *trung bình của các tốc độ*, và tốc độ tỉ lệ với $1/r^6$.

1. Hãy viết một công thức cho khoảng cách $r$ mà hiệu ứng có vẻ như có.
2. Hãy tính nó cho $p = 0{,}5$, $r_1 = 2{,}5$ Å và $r_2 = 4{,}0$ Å, rồi so với trung bình thường.
3. Hãy tính nó cho $p = 0{,}1$. Bây giờ trung bình thường lệch bao xa?
4. Giả sử chỗ thứ hai ở xa đến mức không đóng góp gì. Hãy chứng tỏ rằng khi ấy $r = r_1 \, p^{-1/6}$. $p$ phải nhỏ đến đâu thì khoảng cách mới có vẻ dài gấp đôi?
5. Một NOE đo được cho 3,4 Å. Có người dựng *một* mô hình với đúng 3,4 Å. Mô hình ấy có thể sai ở đâu?
:::

::: exercise exr:noe-break-it {level=3 kind=context}
**Bẻ gãy lập luận: một kết luận từ một NOE vắng mặt.** Đây là một bản báo cáo tự đặt.

> "Ống được nạp trong không khí và đo ngay. Chúng tôi bắt vạch $\ce{CH3}$ ở 2,21 ppm im lặng trong một phần mười giây. Không tín hiệu nào khác cao lên quá mức nhiễu, mà nhiễu là 2 phần trăm. Trong thymol, nhóm $\ce{CH3}$ có một nguyên tử hydrogen ở mỗi bên, cách 2,5 Å. Vậy thymol bị loại, và chất này là carvacrol."

1. Cái tên ở cuối thì đúng. Kết luận có đúng không? Hãy nhìn carvacrol: đáng lẽ các tác giả phải thấy hiệu ứng nào ở đó?
2. Hãy tìm trong bản báo cáo ba điều có thể che một hiệu ứng.
3. Phép so sánh nào trong cùng cái ống ấy đã có thể báo cho họ biết có chỗ không ổn?
4. Hãy viết lại bản báo cáo bằng hai câu đúng.
5. Hãy lập kế hoạch cho một thí nghiệm tốt hơn bằng NOE cho cùng câu hỏi ấy. Bạn bắt cái gì im lặng, và mỗi nghi phạm trong hai nghi phạm trả lời gì?
:::
