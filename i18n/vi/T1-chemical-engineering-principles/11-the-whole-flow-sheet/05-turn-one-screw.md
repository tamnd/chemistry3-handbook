---
title: Vặn một cái núm
source: content/T1-chemical-engineering-principles/11-the-whole-flow-sheet/05-turn-one-screw.md
source_hash: 72afcfb7
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ bạn giải được một nhà máy có vòng tuần hoàn, nghĩa là bạn giải được nó hai lần. Đến đây mới thú vị. Hãy thay đổi một con số, đi vòng lại từ đầu, rồi so sánh. Nhà máy trên giấy trả lời mọi câu hỏi kiểu "nếu ... thì sao", mà chẳng hỏng thứ gì.

Hãy đoán trước đã. Có người khép cái van nhỏ của dòng xả lại một nửa, để chỉ 5 mol rời đi thay vì 10. Ammonia thay đổi thế nào? Dòng tuần hoàn thay đổi thế nào? Và bên nào thay đổi nhiều hơn?

::: figure fig:wfs-plant-with-numbers {fig=t1-11-plant-with-numbers width=1}
Toàn bộ sơ đồ cho 100 mol khí mới: nguyên liệu, vòng tuần hoàn, dòng xả, sản phẩm và nhiệt. Mọi thứ chương này đã tính đều nằm ở đây.
:::

## Một cái van {#sec:wfs-one-valve}

::: example ex:wfs-screw (Dòng xả còn một nửa)
*Câu hỏi.* Trong nhà máy của @fig:wfs-plant-with-numbers, dòng xả giảm từ 10 xuống 5 mol. Điều gì xảy ra theo?

*Quanh toàn bộ.* Argon vẫn phải ra ngoài, 1 mol. Vậy dòng xả có 1 mol argon và 4 mol chất phản ứng. Đã dùng: $99 - 4 = 95$ mol chất phản ứng. Ammonia: 47,5 mol.

*Quanh thiết bị phản ứng.* 95 mol là một phần năm của lượng đi vào: 475 mol. Sau thiết bị phản ứng còn 380 mol.

*Ở chỗ chia.* Dòng xả có $1/5 = 20$ phần trăm argon, nên dòng 5 cũng vậy. 380 mol là 80 phần trăm của dòng 5: 475 mol. Dòng tuần hoàn là $475 - 5 = 470$ mol.

*Nhiệt.* Ở 25 °C, cứ mỗi mol ammonia thì 45,9 kJ đi ra: $47{,}5 \times 45{,}9 = 2180$ kJ, trước đó là 2066 kJ.

*Kiểm tra bằng một vòng.* 470 mol quay về, gồm 376 mol chất phản ứng và 94 mol argon. Trộn: 475 và 95. Phản ứng: 380 và 95. Chỗ chia cho 470/475 của chúng quay về: 376 và 94. Quay về đúng như lúc đi.

*Trả lời.* Thêm 2,5 mol ammonia, và thêm 80 mol phải bơm.

*Nhìn lại.* Dòng tuần hoàn tăng 21 phần trăm, còn ammonia tăng 6 phần trăm. Khí trong thiết bị phản ứng giờ có 16,7 phần trăm argon, trước đó là 8,2.
:::

Và nhà máy cần bao lâu mới cảm thấy điều ấy? Hãy đi vòng từ dòng tuần hoàn cũ với dòng xả mới, rồi nhìn độ dốc của argon: bây giờ là $470/475 = 0{,}989$. Argon cần hơn 400 vòng để sai số chỉ còn 1 phần trăm. Vậy tin tốt đến sớm: thêm ammonia. Tin xấu đến muộn: thêm argon và phải bơm nhiều hơn. Ai vặn một cái van như thế thì đừng đánh giá kết quả ngay trong ngày.

## Bốn cái núm cạnh nhau {#sec:wfs-four-screws}

Một cái núm là một câu chuyện. Bốn cái núm là một tấm bản đồ. Ta vặn mỗi núm một mức như nhau, một phần mười giá trị của nó, và mỗi lần chỉ vặn một núm.

::: figure fig:wfs-screw-and-answers {fig=t1-11-screw-and-answers width=1}
Từng con số của nhà máy được tăng thêm một phần mười, và các thanh cho biết ammonia, dòng tuần hoàn và argon trước thiết bị phản ứng thay đổi ra sao.
:::

| Tăng thêm một phần mười | Ammonia, phần trăm | Dòng tuần hoàn, phần trăm | Argon trước thiết bị phản ứng, phần trăm |
| -------------------------- | --------: | --------: | -------------: |
| khí mới | +10,0 | +10,0 | 0 |
| phần phản ứng trong một lượt | +1,0 | $-9{,}4$ | +8,1 |
| phần rời đi ở chỗ chia | $-0{,}9$ | $-2{,}0$ | $-7{,}6$ |
| argon trong khí mới | $-0{,}1$ | +0,9 | +9,2 |

Các số này là mức thay đổi so với chính giá trị ấy: ở hàng thứ hai, dòng tuần hoàn đi từ 390 xuống 353 mol, tức là ít hơn 9,4 phần trăm.

Tấm bản đồ nói gì (@fig:wfs-screw-and-answers)? Hãy nhìn hàng đầu. Thêm nguyên liệu thì mọi thứ đều thêm. Thành phần không đổi chút nào, vì nhà máy chỉ to ra thôi.

Hàng thứ hai làm nhiều người ngạc nhiên. Một chất xúc tác tốt hơn cho thêm một phần mười phản ứng trong mỗi lượt. Nhà máy có làm ra thêm một phần mười ammonia không? Không, chỉ thêm một phần trăm. Vòng tuần hoàn vốn đã cho mỗi phân tử nhiều cơ hội, nên hầu như chẳng còn gì để được thêm. Nhưng dòng tuần hoàn nhỏ đi một phần mười, và máy bơm cùng đường ống cũng nhỏ theo. Chất xúc tác tốt hơn không trả công bằng ammonia. Nó trả công bằng một vòng nhỏ hơn.

Ở đây bạn thấy vòng tuần hoàn làm gì cho nhà máy: nó *che chở* cho sản phẩm. Thiết bị phản ứng có thể kém đi một phần mười mà ammonia hầu như không đổi. Dòng tuần hoàn hứng thay cú đòn ấy.

::: remark
**Chỉ những bước nhỏ.** Các con số này thuộc về nhà máy này và cho những lần vặn nhỏ. Nếu phần phản ứng trong một lượt giảm từ 20 xuống 10 phần trăm, ammonia giảm còn 40,4 mol và dòng tuần hoàn tăng lên 748 mol. Đừng kéo dài một câu trả lời nhỏ thành câu trả lời lớn. Hãy đi vòng lại.
:::

## Đo dòng nào trước? {#sec:wfs-measure-first}

Không nhà máy nào tự nói ra các con số của mình. Phải có người đo, mà máy đo nào cũng tốn tiền và cũng có sai số. Bạn đặt cái đầu tiên ở đâu, và cái tốt nhất ở đâu?

Hãy hỏi tấm bản đồ. Giả sử bạn chỉ biết mỗi con số một cách gần đúng.

| Bạn biết gì, và chính xác đến đâu | Khi đó ammonia nằm giữa, mol | Khi đó dòng tuần hoàn nằm giữa, mol |
| ------------------------------- | --------------- | --------------- |
| khí mới, đến 1 phần trăm | 44,6 và 45,5 | 386 và 394 |
| phần phản ứng trong một lượt, đến 10 phần trăm | 44,4 và 45,5 | 353 và 434 |
| phần rời đi, đến 10 phần trăm | 44,6 và 45,4 | 382 và 399 |
| argon trong khí mới, đến 20 phần trăm | 44,9 và 45,1 | 383 và 397 |

::: figure fig:wfs-what-to-measure-first {fig=t1-11-what-to-measure-first width=1}
Máy đo nào giúp cho câu hỏi nào. Đĩa càng lớn thì câu trả lời càng phụ thuộc vào con số ấy.
:::

Nếu muốn biết lượng ammonia, hãy đo khí mới, và đo cho kĩ. Ở đó sai một phần trăm cũng tai hại bằng sai mười phần trăm ở thiết bị phản ứng hay ở chỗ chia (@fig:wfs-what-to-measure-first). Còn nếu muốn biết máy bơm phải to cỡ nào, thì con số đáng kể là phần phản ứng trong một lượt.

Nếu bạn hoàn toàn không biết bắt đầu từ đâu? Hãy bắt đầu ở đường bao lớn, như mọi khi. Chỉ có ít dòng cắt qua nó, và chúng cho biết nhà máy làm được gì. Tiếp theo là dòng tuần hoàn, vì nó cho biết nhà máy làm việc ấy *như thế nào*.

::: example ex:wfs-who-did-it (43 thay vì 45)
*Câu hỏi.* Một buổi sáng, nhà máy làm ra 43,0 mol ammonia, mà hôm qua là 45,0. Có thể một trong bốn thứ đã thay đổi: nguyên liệu, phần phản ứng trong một lượt, phần rời đi ở chỗ chia, hoặc argon trong khí mới. Thứ nào đây?

*Đi vòng bốn lần.* Với mỗi nghi phạm, tìm giá trị cho ra 43,0 mol, rồi ghi những gì khác sẽ thấy được:

| Nếu là | Con số phải là | Dòng tuần hoàn, mol | Dòng xả, mol | Argon trước thiết bị phản ứng, phần trăm |
| ---------------- | ------------------ | --------: | --------: | ---------------: |
| nguyên liệu | 95,6 mol chứ không phải 100 | 373 | 9,6 | 8,2 |
| phần phản ứng trong một lượt | 14,2 phần trăm chứ không phải 20 | 546 | 14,0 | 6,2 |
| phần rời đi | 3,8 phần trăm chứ không phải 2,5 | 356 | 14,0 | 5,8 |
| argon trong khí mới | 5,4 phần trăm chứ không phải 1 | 546 | 14,0 | 33,4 |

*Hỏi một máy đo.* Máy đo ammonia không phân biệt được bốn nghi phạm, vì cả bốn đều cho 43,0. Máy đo dòng tuần hoàn nói được nhiều hơn: 373, 546 hay 356 mol. Nếu nó chỉ 546 thì còn hai nghi phạm. Khi ấy hãy lấy một mẫu khí trước thiết bị phản ứng. Có 6 phần trăm argon thì thiết bị phản ứng đã yếu, có 33 phần trăm thì khí mới bị bẩn.

*Trả lời.* Chỉ nhìn ammonia thì không nói được. Bạn cần dòng tuần hoàn, và có một trường hợp cần cả argon.

*Nhìn lại.* Các vòng đi *xuôi*, từ nguyên nhân đến điều bạn sẽ thấy. Bạn đã dùng chúng theo chiều *ngược*, từ điều bạn thấy về nguyên nhân. Bác sĩ cũng làm thế, và người tìm chỗ hỏng trong một chiếc xe cũng vậy.
:::

Có hai điều phải nói thật. Thứ nhất, chúng tôi chỉ cho mỗi lần một nghi phạm ra tay. Hai nghi phạm cùng lúc có thể tạo ra bất cứ cảnh nào ở trên. Thứ hai, nhà máy thật mất khí ở những chỗ không có trên sơ đồ của ta, và không máy đo nào chỉ đúng tuyệt đối.

::: figure fig:wfs-check-screw {fig=t1-11-check-screw width=1}
Câu hỏi tự kiểm tra. Có người đã tăng một trong bốn con số thêm một phần mười. Con số nào?
:::

::: check chk:wfs-screw
1. Trả lời câu hỏi của @fig:wfs-check-screw.
2. Khí mới tăng thêm một phần mười, và cùng lúc đó phần phản ứng trong một lượt giảm một phần mười. Ammonia thay đổi khoảng bao nhiêu?
3. Sếp của bạn muốn có thêm ammonia từ cùng lượng nguyên liệu. Phần phản ứng trong một lượt là 20 phần trăm, và dòng xả là 10 mol. Bạn xem xét con số nào trước?
4. Vì sao ở hàng đầu của bảng, thành phần khí trước thiết bị phản ứng không đổi?
:::
