---
title: Các sản phẩm ngồi ở đâu?
source: content/B1-biochemistry/09-inhibitors/06-where-do-the-products-sit.md
source_hash: f02c649d
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Chương 8, 29 mẫu của năm 1913 đã nói cho bạn hai con số, khi các sản phẩm được phép vào túi. Nhưng ai bảo rằng các sản phẩm ngồi *trong túi*? Chúng có thể ngồi ở một chỗ khác. Trong bài thực hành này, hai định luật đứng trước cùng một bảng số. Bạn cần một buổi tối, một bảng tính, và giấy kẻ ô cho phần thứ hai. Chưa có ai làm thử trang này, nên chúng tôi không nói được nó mất bao lâu.

## Ta đang ở đâu {#sec:inh-lab-start}

Bạn có hai định luật. Trong cả hai, các sản phẩm là một cái phanh, với một con số $a$ cho cả hai sản phẩm gộp lại, và $P$ là lượng sản phẩm đã sinh ra.

- *Cùng một chỗ:* $r = r_\mathrm{max}[\mathrm{S}]\,/\,([\mathrm{S}] + K_\mathrm{M}(1 + aP))$.
- *Một chỗ khác:* $r = r_\mathrm{max}[\mathrm{S}]\,/\,\bigl(([\mathrm{S}] + K_\mathrm{M})(1 + aP)\bigr)$.

Cộng lại cho cả một lần đo, định luật thứ nhất cho thời gian của @eq:mmk-integrated. Định luật thứ hai, với $L = \ln\bigl([\mathrm{S}]_0/([\mathrm{S}]_0 - P)\bigr)$, cho
$$ r_\mathrm{max}\,t = P + \tfrac12 aP^2 + K_\mathrm{M}\bigl((1 + a[\mathrm{S}]_0)\,L - aP\bigr). $$ {#eq:inh-integrated-other}

Hãy thử công thức này trước khi dùng. Với $a = 0$ nó phải là định luật đơn giản, và đúng là như thế.

Trước khi bắt đầu, hãy đoán: hai định luật có khớp với 29 mẫu tốt như nhau không?

::: lab lab:inh-two-products (Hai chỗ ngồi cho hai sản phẩm) {kind=data data=michaelis-menten-1913}

**Các mẫu.** Phần một dùng 29 mẫu in trong @lab:mmk-invertase-1913. Phần hai dùng những ống đã được cho sẵn một sản phẩm trước lúc bắt đầu [@johnson2011]. Cột cuối cho biết ống không có sản phẩm khởi đầu nhanh hơn bao nhiêu lần.

| Sucrose, mmol/L | Sản phẩm thêm vào, mmol/L | Chậm đi mấy lần |
| ------------ | -------------------- | ------------ |
| 83,3 | glucose 83,3 | 1,18 |
| 83,3 | fructose 83,3 | 1,26 |
| 41,6 | glucose 83,2 | 1,27 |
| 41,6 | fructose 83,2 | 1,43 |
| 41,6 | fructose 83,3 | 1,33 |

**Với bảng tính.**

1. *Cùng một chỗ.* Lấy bảng tính của bạn từ @lab:mmk-invertase-1913, hoặc làm một bảng mới có các cột $P$, $T$, $r$ và $m$ như ở đó đã nói. Thả cả $K_\mathrm{M}$, $r_\mathrm{max}$ và $a$ ra, và làm cho tổng các bình phương nhỏ nhất mà bạn làm được. Ghi lại ba con số và tổng.
2. *Một chỗ khác.* Chép bảng tính ra một bản nữa. Trong bản ấy, lấy $T$ từ @eq:inh-integrated-other và $r$ từ định luật thứ hai ở trên. Khớp lại, bắt đầu từ $K_\mathrm{M}$ = 25, $r_\mathrm{max}$ = 1 và $a$ = 0,01.
3. *So hai tổng.* Định luật nào có tổng nhỏ hơn? Chênh lệch có lớn không?
4. *So các con số.* Bây giờ hai định luật không đồng ý với nhau về $K_\mathrm{M}$, về $r_\mathrm{max}$ và về $a$. Mỗi thứ lệch bao nhiêu lần?

**Với giấy.**

1. Lấy mỗi số lần chậm đi rồi bớt 1. Đó là *phần dôi*. Cộng phần dôi của glucose và của fructose ở 83,3 mmol/L sucrose. Làm như thế ở 41,6, với trung bình của hai giá trị cho fructose.
2. Tính xem mỗi định luật đoán trước hai tổng ấy là bao nhiêu. Ở cùng một chỗ, phần dôi là $aP\,K_\mathrm{M}/(K_\mathrm{M} + [\mathrm{S}])$; ở một chỗ khác, nó là $aP$. Ở đây $P$ là 83,3 mmol/L. Hãy dùng $K_\mathrm{M}$ và $a$ thuộc về từng định luật. Nếu bạn chưa làm phần một, hãy lấy 16,4 mmol/L và 0,028 L/mmol cho cùng một chỗ, còn 26,9 và 0,0127 cho một chỗ khác.
3. Vẽ một đồ thị với sucrose ở trục dưới và phần dôi hướng lên trên. Đặt vào đó hai chấm đo được của bạn và hai đường cong.

**Câu của bạn.** Hãy viết tiếp câu này cho một người bạn: "Các sản phẩm ngồi \_\_\_\_, và tôi biết điều ấy từ \_\_\_\_ chứ không phải từ \_\_\_\_."

:::

## Hãy so sánh {#sec:inh-lab-compare}

Hãy làm việc của bạn trước. Chương trình tính phần đã bị cắt cho từng thời điểm mà không đi đường tắt. Bảng tính thì làm như bạn làm.

| Định luật và cách làm | $K_\mathrm{M}$, mmol/L | $r_\mathrm{max}$, mmol/(L min) | $a$, L/mmol | Tổng các bình phương |
| ---------------------- | ------------ | ------------ | ------------ | ------------ |
| cùng một chỗ, chương trình | 16,4 ± 1,5 | 0,764 ± 0,029 | 0,028 ± 0,006 | 0,0094 |
| cùng một chỗ, bảng tính | 17,4 | 0,776 | 0,0279 | 0,0101 |
| một chỗ khác, chương trình | 26,9 ± 2,3 | 0,98 ± 0,06 | 0,0127 ± 0,0021 | 0,0087 |
| một chỗ khác, bảng tính | 27,9 | 0,99 | 0,0127 | 0,0091 |

Table: Hai định luật và cùng 29 mẫu ấy.

- *Các lần đo không quyết định được.* Định luật với chỗ ngồi *sai* lại khớp tốt hơn một chút. Chênh lệch chưa đến một phần mười của một tổng nhỏ, và với 29 mẫu thì điều ấy không có nghĩa gì. Mỗi định luật uốn ba con số của nó cho đến khi nó nằm trên các chấm.
- *Vì sao không?* Trong những lần đo này, sản phẩm luôn luôn có được là nhờ mất đường. Khi có nhiều sản phẩm thì còn ít đường. Vì thế các lần đo không bao giờ cho thấy trường hợp tách được hai định luật: nhiều sản phẩm *và* nhiều đường.
- *Sản phẩm thêm vào mới quyết định.* Hai tổng đo được là 0,44 và 0,65. Cùng một chỗ thì đoán trước 0,39 và 0,66. Một chỗ khác thì đoán trước 1,06 cả hai lần. Ở 83,3 mmol/L, con số ấy sai hơn hai lần, xa hơn nhiều so với mức mà một cây thước đặt trên đường cong có thể sai. Một cái phanh yếu hơn ở chỗ khác có cứu được định luật này không? Khi đó các lần đo lại khớp kém đi. Khi chúng tôi khớp các mẫu và hai loại ống ấy cùng một lúc, chỗ khác để lại tổng lớn hơn.
- *Và chiều thay đổi.* Khi ít đường hơn, cái phanh mạnh lên. Một cái phanh ở chỗ khác thì chẳng để ý gì.

Vậy một phép khớp tốt không phải là nhân chứng cho một hình ảnh về các phân tử. Phải có người thay đổi riêng một điều. Hai tác giả của năm 1913 đã làm việc ấy, với vài ống làm thêm.

## Điểm của bạn {#sec:inh-lab-points}

Hãy tự cho điểm, tất cả là hai mươi.

| Phần | Điểm | Đọc lại |
| ---------------------------------------- | ------ | ------------ |
| ba con số có đơn vị cho cùng một chỗ | 4 | @sec:mmk-products |
| ba con số có đơn vị cho một chỗ khác | 4 | @sec:inh-slower-hands |
| hai tổng các bình phương, và "các lần đo không quyết định được" | 4 | @sec:mmk-how-sure |
| phần dôi đo được và phần dôi đoán trước trong một đồ thị | 5 | @ex:inh-less-sugar |
| câu của bạn | 3 | @sec:inh-put-it-in |

## Thay đổi một điều {#sec:inh-lab-change}

- *Mỗi sản phẩm một hằng số.* Cho glucose và fructose mỗi chất một $K_\mathrm{I}$ riêng rồi khớp cả 29 mẫu. Bảng tính của bạn làm gì? (Hai sản phẩm lúc nào cũng có lượng bằng nhau. Vì thế các lần đo chỉ biết *tổng* $1/K_\mathrm{I} + 1/K_\mathrm{I}'$.)
- *Chỉ lấy các mẫu sớm.* Giữ 17 mẫu mà ở đó chưa đến một nửa số đường đã bị cắt. Khi đó chương trình của chúng tôi cho $a$ = 0,008 ± 0,018 L/mmol với cùng một chỗ. Những mẫu này biết gì về cái phanh?
- *Dự tính một ống.* Bạn được làm thêm một ống nữa. Bạn lấy bao nhiêu sucrose, bao nhiêu glucose và bao nhiêu fructose để tách hai định luật rõ nhất?
