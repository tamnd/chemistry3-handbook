---
title: Hãy nhìn hình dạng của nó
source: content/B1-biochemistry/13-finding-and-weighing-biomolecules/05-see-its-shape.md
source_hash: 58619194
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã bắt được nó, và bạn biết tên nó. Nó trông ra sao? Không kính hiển vi nào dùng ánh sáng nhìn thấy được mà cho xem được nó. Một protein rộng 4 nm, còn một sóng ánh sáng dài gấp trăm lần. Có ba cách đi vòng qua trở ngại này, và mỗi cách thấy một thứ khác nhau.

## Ba cách nhìn {#sec:wgh-three-ways}

**Một tinh thể và tia X.** Tia X có những sóng ngắn cỡ độ dài một liên kết. Một phân tử làm chúng lệch đi quá yếu. Trong một tinh thể, hàng tỉ phân tử giống nhau đứng thành hàng thành lối, và tất cả cùng làm tia lệch về những hướng như nhau. Từ hình các vết, một máy tính tìm ra những chỗ electron dày đặc, và người ta dựng chuỗi vào trong đám mây ấy. Lysozyme là enzyme đầu tiên được nhìn thấy theo cách này, vào năm 1965 [@wikipedialysozyme2026]. Cái giá là tinh thể: nhiều protein không chịu tạo tinh thể, nhất là những protein có các phần lỏng lẻo.

**Một nam châm mạnh.** NMR để protein ở yên trong nước. Nó không chụp ảnh. Nó đo xem những nguyên tử hydrogen nào ở gần nhau, hàng nghìn khoảng cách ngắn, và một máy tính tìm những kiểu cuộn gấp trong đó tất cả các khoảng cách ấy cùng đúng. Vì vậy người ta không nhận được một mô hình mà cả một bó mô hình. Cách này tốt nhất với các protein nhỏ.

**Nước đông lạnh và electron.** Người ta làm đông một màng mỏng dung dịch nhanh đến mức nước không kịp tạo tinh thể. Các protein bị giữ lại trong đó, mỗi cái nằm một kiểu. Một kính hiển vi electron chụp một trăm nghìn tấm ảnh xám và lấm tấm hạt, và một máy tính cộng những tấm cho thấy cùng một mặt. Phương pháp này, cryo-EM, không cần tinh thể, và nó làm tốt nhất với những thứ *lớn*. Protein nhỏ thì khó với nó.

Cách thứ tư thì không nhìn gì cả. Một máy tính đã học từ các cấu trúc đã biết *dự đoán* hình dạng từ trình tự. Năm 2024, một nửa giải Nobel được trao cho những người làm ra một chương trình như thế, và nay có dự đoán cho gần như tất cả 200 triệu protein đã biết [@nobelchemistry2024]. Các dự đoán thường tốt. Nhưng một dự đoán không phải là một phép đo. Khi mở một tệp, trước hết hãy xem nó là thứ nào trong hai thứ ấy.

## "2 Å" nghĩa là gì {#sec:wgh-two-angstrom}

Mỗi cấu trúc từ tinh thể đi kèm một con số, *độ phân giải* của nó, chẳng hạn 1,8 Å. Nó nói những chi tiết mịn đến đâu còn có trong các vết đo được. Con số *nhỏ* là tốt. Nó không phải là khoảng sai số. Vị trí của một nguyên tử được biết rõ hơn thế, vì người ta còn biết các liên kết dài bao nhiêu và chúng tạo với nhau những góc nào.

::: figure fig:wgh-two-angstrom {fig=b1-13-what-two-angstrom-means width=1}
Cùng một vòng phẳng gồm sáu nguyên tử carbon ở 1,0; 2,0 và 3,5 Å. Ở 1 Å, mỗi nguyên tử có một ngọn đồi riêng. Ở 2 Å, bạn thấy một cái vòng có lỗ. Ở 3,5 Å chỉ có một đám mây dẹt, và chỉ ai biết trình tự mới biết trong đó có một cái vòng. Tính ra.
:::

Hãy nhớ hình này khi bạn thấy một mô hình ở 3,5 Å mà mọi nguyên tử đều là những viên bi nhỏ sắc nét. Các viên bi là do chương trình vẽ. Chúng là thứ mà các tác giả đã đặt vào đám mây, với những lí do tốt, chứ không phải thứ mà các tia đã cho thấy từng cái một.

## Một tệp không nói điều gì {#sec:wgh-file-leaves-out}

::: figure fig:wgh-file {fig=b1-13-what-a-file-leaves-out width=1}
Ubiquitin từ 1UBQ, một tinh thể ở 1,8 Å. Chuỗi được tô màu theo mức độ sắc nét mà mỗi phần được nhìn thấy. Đầu chuỗi với bốn gốc cuối thì nhoè, vì nó chuyển động.
:::

Hãy lấy một tệp tốt, ubiquitin trong 1UBQ [@pdb1ubq], và hỏi xem cái gì *không* có trong đó.

- **Các nguyên tử hydrogen.** Tệp có 602 nguyên tử của protein. Phân tử có 1231. Thiếu cả 629 nguyên tử hydrogen, hơn một nửa, vì tia X bị electron làm lệch, mà một nguyên tử hydrogen chỉ có một electron. Ta biết phần lớn chúng phải ở đâu, nhưng ở đây không ai đã nhìn thấy chúng.
- **Chuyển động.** Mỗi nguyên tử có một con số cho độ nhoè của nó. Trong phần lớn chuỗi này, độ nhoè chừng 0,4 Å. Ở bốn gốc cuối, nó là từ 0,6 đến 0,7 Å, và với những gốc cuối cùng, tệp nói rằng chỉ thấy chúng ở chỗ này trong một phần tư số phân tử. Một đầu chuỗi lỏng lẻo thì vẫy qua vẫy lại, và một tệp cho thấy một khoảnh khắc của cái vẫy ấy, hoặc không cho thấy gì.
- **Nước.** Tệp có 58 phân tử nước. Trong tinh thể có nhiều hơn thế, nhưng chúng không đứng yên.
- **Đời sống của nó.** Tệp không nói trong tế bào protein gặp ai, nó tồn tại bao lâu, hay nó làm gì. Tinh thể lớn lên trong một cái ống, và người ta đo nó khi lạnh hoặc ở nhiệt độ phòng, nhưng không phải trong một tế bào.

Vậy một cấu trúc là bức hình tốt nhất ta có, và nó là một bức hình. Từ Chương 5 đến Chương 9, mỗi hình vẽ có tên một tệp đều dựa trên một phép đo như thế. Bây giờ bạn biết các nguyên tử trong đó đáng tin đến đâu.

::: check chk:see-its-shape
1. Tệp nào cho thấy chi tiết mịn hơn, tệp ở 1,5 Å hay tệp ở 3,0 Å?
2. Trong một tệp, thiếu một đoạn vòng gồm tám gốc giữa gốc 40 và gốc 49. Có phải các tác giả đã quên nó không?
3. Bạn muốn biết hình dạng của một protein 300 nghìn g/mol không bao giờ tạo tinh thể. Bạn thử cách nào trước?
4. Một trang viết "cấu trúc của protein X", và bằng chữ nhỏ "dự đoán". Bạn được kết luận gì, và không được kết luận gì?
:::
