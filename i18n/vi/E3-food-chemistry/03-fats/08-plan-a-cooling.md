---
title: Lập kế hoạch làm nguội
source: content/E3-food-chemistry/03-fats/08-plan-a-cooling.md
source_hash: a3126da6
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các con số do tác giả của nghiên cứu đo. Một tác nhân AI đã lấy chúng từ bài báo mở, và một chương trình so chúng với trang này. Chưa có bạn đọc nào làm bài này cho chúng tôi.

## Câu hỏi {#sec:snp-data-lab}

Bạn có sáu nhiệt độ nóng chảy và một cây bút chì. Bạn có viết ra được một con đường nhiệt độ kết thúc với dạng V mà không có gì khác không? Và một khối nóng chảy trong phòng thí nghiệm thật có diễn ra đúng như một kế hoạch thế này không?

::: lab lab:snp-plan-a-cooling (Đường đến dạng V) {kind=data data=cocoa-butter-cooling}

Bạn cần bút chì và giấy kẻ ô. Bài này mất khoảng 40 phút. Nhiệt độ nóng chảy của các dạng I đến VI là 17,3; 23,3; 25,5; 27,5; 33,8 và 36,3 °C.

**Phần 1: kế hoạch.** Che @ex:snp-cool lại.

1. Vẽ một trục từ 15 đến 50 °C, và một đường nằm ngang cho mỗi nhiệt độ nóng chảy.
2. Vẽ một con đường từ 50 °C đến 20 °C. Nó có thể đi xuống, đợi, đi lên rồi lại đợi. Ở cuối chỉ có dạng V.
3. Trên mỗi đoạn đường, viết xem dạng nào có thể đến ở đó và dạng nào chảy ra.
4. Mỗi bước đợi cho phép sai bao nhiêu độ, về phía trên và về phía dưới?

**Phần 2: một khối nóng chảy thật.** Một nhóm ở Bỉ làm chảy một loại bơ ca cao và làm nguội nó theo hai cách [@declerck2021]. Cả hai phần đi từ 65 °C xuống 0 °C và ở đó 90 phút. Phần *không nghỉ* sau đó được làm ấm từng bước, mỗi bước một giờ. Phần *có nghỉ* thì trước hết lên 26 °C trong 40 giờ rồi trở lại 0 °C trong 90 phút, sau đó mới đi qua cùng những bước ấy.

| Giữ ở, °C | Không nghỉ: dạng | Nhiệt làm nóng chảy, J/g | Có nghỉ: dạng | Nhiệt làm nóng chảy, J/g |
| ---: | ---------- | ----------: | ----- | ----------: |
| 0 | α | 89,2 ± 0,9 | β | 140,3 ± 1,7 |
| 5 | α, một ít β′ | 96,1 ± 2,3 | β | 147,6 ± 1,2 |
| 15 | β′, một ít α | 101,8 ± 0,6 | β | 134,1 ± 5,3 |
| 25 | β′ và β | 54,7 ± 2,6 | β | 129,5 ± 0,9 |

Table: Các tinh thể mà tia X tìm thấy, và lượng nhiệt làm nóng chảy một gam. Mỗi con số là trung bình của hai lần đo, và dấu ± chỉ một độ lệch chuẩn.

5. **Đọc từ trên xuống ở phía trái.** Kiểu nào đến trước, và các kiểu khác theo sau với thứ tự nào? Hãy so với @fig:snp-stairs.
6. **Khác biệt ở 0 °C có thật không?** Độ không chắc chắn của một hiệu số là $\sqrt{s_1^2 + s_2^2}$. Hai lượng nhiệt chênh nhau bao nhiêu lần độ không chắc chắn ấy?
7. **Ở 25 °C, phía trái chỉ cần một nửa lượng nhiệt.** Hãy nêu một lí do. Đừng nói là tinh thể kém hơn.
8. **Thử định luật.** Ở 26 °C, mẫu có nghỉ không phải đã rắn hết. Hãy lấy lượng nhiệt ở 25 °C và ở 0 °C để ước lượng xem phần nào còn lỏng. Phần còn lại này đến sau mới cứng, ở 0 °C. Nó đã nhận dạng nào, và trong cột bên trái thì nó sẽ nhận dạng nào?

:::

::: figure fig:snp-histories {fig=e3-03-data-two-histories width=1}
Tám lượng nhiệt vẽ thành cột, với một độ lệch chuẩn về phía trên và phía dưới. Số liệu: Declerck và cộng sự 2021 [@declerck2021], CC BY 4.0. Chúng tôi vẽ hình từ các bảng trong bài báo.
:::

## Chúng tôi tìm thấy gì

*Kế hoạch.* Một con đường tốt là 50 °C, rồi 27 °C, rồi 31,5 °C, rồi xuống từ từ. Bước đầu còn dư 13,7 °C ở trên dạng VI. Bước ở 31,5 °C có thể lệch xuống 4,0 °C và lên 2,3 °C. Chính giữa khoảng trống, 30,6 °C, sẽ là chỗ an toàn nhất. Những con đường khác cũng được. Nếu bạn đợi ở 29 °C ngay từ đầu thì chỉ V và VI ở dưới nhiệt độ nóng chảy của chúng, mà VI thì không đến từ khối nóng chảy. Khi ấy bạn không cần làm ấm lần thứ hai, nhưng bạn cần nhiều kiên nhẫn, vì ở 29 °C ngọn đồi của dạng V vẫn còn cao.

*Phía trái.* α đến trước, rồi β′, và β đến sau cùng. Đó là thứ tự của bậc thang. Không ai thêm vào thứ gì. Hơi ấm cho các phân tử chuyển động, và mỗi kiểu chuyển sang một kiểu bền hơn.

*Độ không chắc chắn.* Khác biệt ở 0 °C là 51,1 J/g, và độ không chắc chắn của nó là $\sqrt{0{,}9^2 + 1{,}7^2} = 1{,}9$ J/g. Như thế là gấp 27 lần độ không chắc chắn. Nhưng mỗi con số chỉ có hai lần đo, nên chính độ không chắc chắn cũng chưa được biết rõ.

*Một nửa lượng nhiệt.* Phần đã lỏng thì không lấy nhiệt nào để nóng chảy nữa. Ở 25 °C, toàn bộ α đã hết, và nhiều phần của nó chưa trở lại thành chất rắn. Bài báo đo phần rắn theo một cách khác, và nó ở dưới một nửa [@declerck2021].

*Định luật.* Thương số của hai lượng nhiệt là $129{,}5/140{,}3 = 0{,}92$. Vậy ở 25 °C còn khoảng 8 phần trăm là lỏng. Ở 0 °C, phần ấy có tinh thể β ở khắp chung quanh. Tia X chỉ tìm thấy β ở đó, mặc dù khối nóng chảy không có mầm thì làm ra α ở nhiệt độ này. Các tác giả cũng nói đến một trí nhớ của tinh thể [@declerck2021].

**Số liệu nói điều gì.** Cùng một thứ bơ ca cao ở cùng một nhiệt độ, 0 °C, là α hoặc β. Nhiệt kế chỉ 0 °C cho cả hai. Quá khứ làm nên khác biệt.

**Những điều số liệu không nói.** Chúng chỉ thử định luật với 8 phần trăm cuối. Chúng cũng không nói một khối nóng chảy được khuấy thì làm gì trong mười phút. Nghiên cứu này đợi 40 giờ, còn người làm sô-cô-la thì không thể.

**Một cái bẫy.** Tinh thể cuối cùng của mẫu có nghỉ nóng chảy ở 38 đến 40 °C, còn trong danh sách của chúng ta, dạng V nóng chảy ở 33,8 °C và dạng VI ở 36,3 °C. Đó có phải là dạng thứ bảy không? Không. Phòng thí nghiệm làm mẫu ấm lên không nghỉ và ghi lại lúc phần chất béo *cuối cùng* thành lỏng. Danh sách thì ghi nhiệt độ mà *phần lớn* của một dạng nóng chảy. Hai con số cùng tên không nhất thiết đo cùng một điều.

**Thay đổi một điều.** Giả sử lần nghỉ là ở 22 °C chứ không phải 26 °C. Bài báo ghi khoảng nóng chảy của α là 17,1 đến 24,0 °C [@declerck2021]. Sau 40 giờ, bạn sẽ tìm thấy gì? Hãy nói trước xem bạn chắc chắn về điều gì.
