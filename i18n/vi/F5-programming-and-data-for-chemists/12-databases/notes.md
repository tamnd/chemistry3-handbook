---
title: Ghi chú
source: content/F5-programming-and-data-for-chemists/12-databases/notes.md
source_hash: 9b3d2206
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Các trang quy định ra đời từ một rắc rối của thời web còn non trẻ. Martijn Koster viết ra dạng đầu tiên năm 1994, và suốt 28 năm người ta chỉ ngầm thoả thuận với nhau về nó. Tháng 9 năm 2022 nó thành một tiêu chuẩn có số hẳn hoi, RFC 9309 [@rfc9309]. Chính tiêu chuẩn ấy nói rằng đây không phải là cách để khoá một cánh cửa.

Crystallography Open Database bắt đầu năm 2003. Những người lập ra nó muốn ai cũng dùng được dữ liệu tinh thể miễn phí [@grazulis2012]. Các nhóm khác nghĩ như vậy cho những loại dữ liệu khác. MassBank chẳng hạn gom các phổ khối lượng mà nhiều phòng thí nghiệm đem cho [@horai2010]. Bài báo ấy chúng tôi chỉ đọc phần tóm tắt.

Số CAS thì nhiều tuổi hơn tất cả những thứ này. Bạn đã gặp chúng ở @sec:smi-cas, cùng với lí do của chữ số cuối.
:::

## Dành cho thầy cô

::: note {for=teachers}
Chương này không cần máy tính. Mọi kết quả đều in sẵn, và dù thế nào thì cái phong bì của @sec:dbs-check-digit vẫn là cách mở đầu hay nhất. Hãy phát cho nửa lớp những con số đúng, cho nửa kia những con số có hai chữ số đổi chỗ, rồi để hai bên trao đổi.

Máy chủ tập dượt cũng chơi được mà không cần máy tính. Một học sinh làm máy chủ và giữ tấm thẻ có năm kiểu trả lời. Các bạn khác lần lượt đến bàn với một mẩu giấy. Một học sinh nữa viết nhật kí. Sau mười phút, nhật kí cho biết ai đã đến quá nhiều lần.

Ý nghĩ sau @mis:dbs-in-the-database là do chúng tôi tự đoán từ bài báo của Fourches và các đồng nghiệp. Bài báo đếm lỗi trong các cơ sở dữ liệu, chứ không hỏi người học tin điều gì [@fourches2010]. Với @mis:dbs-two-is-proof, chúng tôi không tìm thấy nghiên cứu nào.

Nếu lớp làm bước 7 của bài thực hành, chỉ một máy tính hỏi chứ không phải ba mươi. Ba mươi máy tính đứng sau một đường mạng của trường trông y như một chương trình bất lịch sự. Bài thực hành này chưa có người nào làm thử.
:::

## Các con số lấy từ đâu

- *Sổ đăng kí.* Số chất đã đăng kí lấy từ trang của CAS [@cas2026].
- *Nước đá.* Tệp của mục 1538173 nằm trong `data/F1/cod-1538173-ice`, kèm giấy phép và ngày tháng. Nó lấy từ Goto, Hondoh và Mae [@goto1990]. Bài báo của họ chúng tôi chỉ đọc phần tóm tắt. Ở đó có nhiệt độ và độ dài liên kết 0,82 Å. Khối lượng riêng của nước đá ở 0 °C tính từ công thức của IAPWS [@iapws2009]. Các khối lượng riêng của nước lấy từ NIST Chemistry WebBook [@nistfluid2026].
- *Muối và thạch anh.* Cạnh ô mạng của muối lấy từ Swanson và Fuyat [@swanson1953], khối lượng riêng của muối lấy từ PubChem [@pubchemsalt2026]. Ô mạng và khối lượng riêng của thạch anh lấy từ Handbook of Mineralogy [@handbookquartz].
- *Độ tan.* Muối và đường lấy từ PubChem [@pubchemsolubility2026].
- *Nhiệt độ sôi.* Các alkane của @fig:dbs-outlier và các alcohol của @exr:dbs-alcohols là những giá trị trung bình trong `data/O1/families-nist`, từ NIST Chemistry WebBook. Trong mỗi hàng chúng tôi đã đổi một giá trị, và trang sách có nói điều đó.
- *Lỗi trong các cơ sở dữ liệu.* Các con số ở @sec:dbs-way lấy từ một bài báo gom lại kết quả đếm của những người khác [@fourches2010].
- *Kết quả in ra.* Mọi kết quả in ra trên các trang này là của các chương trình trong `examples/F5`, chạy trên một máy tính dùng Linux và Go 1.26.5. Các thời điểm trong nhật kí mỗi lần chạy lại khác đi một chút. Các tổng, các khối lượng riêng và hàng đợi đã được tính lại một lần nữa bằng một chương trình viết trong ngôn ngữ khác.
- *Những gì bịa ra.* Các danh sách mẫu nước, máy chủ tập dượt và các bản ghi của nó, hai cửa hàng, tủ hoá chất của trường học, bốn chương trình đứng trước cửa, và mọi nhân vật.

## Từ đây đi tiếp

Tập F9 tìm kiếm cấu tạo thay vì con số, và dọn sạch những danh sách dài hơn của chúng ta nhiều. Ở Tập F3 bạn học phải làm gì khi hai giá trị đo khác nhau mà cả hai đều trung thực. Ở Tập P3 bạn thấy được người ta làm ra một bảng nhiệt từ hàng trăm phản ứng như thế nào, để các tổng của @exr:dbs-sign khớp ở mọi chỗ.

## Cùng trao đổi

1. Bạn tìm thấy một con số sai trong một cơ sở dữ liệu lớn, và bạn mất một tiếng để chứng minh nó sai. Bạn có viết thư cho họ không? Điều gì sẽ làm cho việc ấy dễ hơn?
2. Một dịch vụ miễn phí không có trang quy định và không nói lời nào về các chương trình. Vậy có phải làm gì cũng được không?
3. Ba người lần lượt kiểm tra cùng một danh sách. Như thế có tốt hơn một người kiểm tra ba lần không? Nếu người thứ hai biết người thứ nhất đã tìm ra gì thì sao?
4. Khi có người chứng tỏ một bản ghi là sai, cơ sở dữ liệu có nên vứt ngay bản ghi ấy đi không?
