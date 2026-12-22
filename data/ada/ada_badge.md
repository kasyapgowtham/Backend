# ADA examples for Lift <UX type="badge">

---

## ADA FIX (badge) from app/src/Pages/Bam/GenerateSample/#Index.root.jsx
BEFORE:
```jsx
                            <UX mode="default" type="badge" className="file-upload-badge">
                                {AppContext.model.getValue('uploadDocumentFile.fileUpload[0].name')}
                                <UX
                                    symbol="far fa-times-circle text-danger"
                                    type="icon"
                                    className="p-0"
                                    ariaLabel={AppContext.model.getValue('uploadDocumentFile.fileUpload[0].name') + ' ' + rawFileSizeToKB(AppContext.model.getValue('uploadDocumentFile.fileUpload[0].size.raw'),) + ' ' + ' Remove file'}
                                    click={() => {
                                        resetFile(false);
                                    }}></UX>
                            </UX>
                            <UX mode="warning" type="badge">
                                {rawFileSizeToKB(
```
AFTER (ADA compliant):
```jsx
                            <UX mode="default" type="badge" className="file-upload-badge">
                                {AppContext.model.getValue('uploadDocumentFile.fileUpload[0].name')}
                                <UX
                                    symbol="far fa-times-circle text-danger"
                                    type="icon"
                                    className="p-0"
                                    ariaLabel={AppContext.model.getValue('uploadDocumentFile.fileUpload[0].name') + ' ' + rawFileSizeToKB(AppContext.model.getValue('uploadDocumentFile.fileUpload[0].size.raw'),) + '  Remove file'}
                                    click={() => {
                                        resetFile(false);
                                    }}></UX>
                            </UX>
                            <UX mode="warning" type="badge">
                                {rawFileSizeToKB(
```

---

## ADA FIX (badge) from app/src/Pages/ViewAndMaintain/TRA/AddTAAPetition-Non-ColoradoEmployerInformation/#index.root.jsx
BEFORE:
```jsx
                            <UX type="badge" className="file-upload-badge">
                                {AppContext.model.getValue('fileUpload[0].name')}
                                <UX
                                    symbol="far fa-times-circle text-danger"
                                    type="icon"
                                    className="p-0"
                                    ariaLabel={AppContext.model.getValue('fileUpload[0].name') + ' ' + rawFileSizeToKB(AppContext.model.getValue('fileUpload[0].size.raw'),) + ' ' + ' Remove file'}
                                    click={() => {
                                        resetFile();
                                    }}></UX>
                            </UX>
                            <UX mode="warning" type="badge">
                                {rawFileSizeToKB(
```
AFTER (ADA compliant):
```jsx
                            <UX type="badge" className="file-upload-badge">
                                {AppContext.model.getValue('fileUpload[0].name')}
                                <UX
                                    symbol="far fa-times-circle text-danger"
                                    type="icon"
                                    className="p-0"
                                    ariaLabel={AppContext.model.getValue('fileUpload[0].name') + ' ' + rawFileSizeToKB(AppContext.model.getValue('fileUpload[0].size.raw'),) + '  Remove file'}
                                    click={() => {
                                        resetFile();
                                    }}></UX>
                            </UX>
                            <UX mode="warning" type="badge">
                                {rawFileSizeToKB(
```

---

## ADA FIX (badge) from app/src/Pages/PUA/PUAWageInformation/#Index.root.jsx
BEFORE:
```jsx
                                <UX type="section" sectionType="span">
                                    <UX mode="default" type="badge" className="file-upload-badge">
                                        {selectedFile.name}
                                        <UX
                                            className="p-0 m-0"
                                            type="button"
                                            arialabel={`Remove file ${selectedFile.name}`}
                                            click={() => {
                                                ResetFile();
                                            }}
                                        >
                                            <Icon
                                                symbol="fa fa-crosshairs"
```
AFTER (ADA compliant):
```jsx
                                <UX type="section" sectionType="span">
                                    <UX mode="default" type="badge" className="file-upload-badge">
                                        {selectedFile.name}
                                        <UX
                                            className="p-0 m-0"
                                            type="button"
                                            id="resetbutton"
                                            ariaLabel={Util.getLabelValue('removefile') + ' ' + AppContext.model.getValue('uploadDocument.fileUpload[0].name') + ' ' + rawFileSizeToKB(AppContext.model.getValue('uploadDocument.fileUpload[0].size.raw'))}
                                            click={() => {
                                                ResetFile();
                                            }}
                                        >
                                            <Icon
                                                symbol="fa fa-crosshairs"
```

---

## ADA FIX (badge) from app/src/Pages/Bam/GenerateSample/#Index.root.jsx
BEFORE:
```jsx
                            <UX mode="default" type="badge" className="file-upload-badge">
                                {AppContext.model.getValue('uploadDocumentFile.fileUpload[0].name')}
                                <UX
                                    symbol="far fa-times-circle text-danger"
                                    type="icon"
                                    className="p-0"
                                    click={() => {
                                        resetFile();
                                    }}></UX>
                            </UX>
                            <UX mode="warning" type="badge">
                                {rawFileSizeToKB(
                                    AppContext.model.getValue(
                                        'uploadDocumentFile.fileUpload[0].size.raw',
```
AFTER (ADA compliant):
```jsx
                            <UX mode="default" type="badge" className="file-upload-badge">
                                {AppContext.model.getValue('uploadDocumentFile.fileUpload[0].name')}
                                <UX
                                    symbol="far fa-times-circle text-danger"
                                    type="icon"
                                    className="p-0"
                                    ariaLabel={AppContext.model.getValue('uploadDocumentFile.fileUpload[0].name') + ' ' + rawFileSizeToKB(AppContext.model.getValue('uploadDocumentFile.fileUpload[0].size.raw'),) + ' ' + ' Remove file'}
                                    click={() => {
                                        resetFile(false);
                                    }}></UX>
                            </UX>
                            <UX mode="warning" type="badge">
                                {rawFileSizeToKB(
                                    AppContext.model.getValue(
                                        'uploadDocumentFile.fileUpload[0].size.raw',
```

---

## ADA FIX (badge) from app/src/Pages/FFUploadDocument/FFUploadDocumentBody.jsx
BEFORE:
```jsx
                        <UX type="row">
                            <UX type="column">
                                <UX type="section" sectionType="span">
                                    <UX mode="default" type="badge" className="file-upload-badge">
                                        {AppContext.model.getValue('uploadDocument.fileUpload')[0].name}
                                        <UX
                                            symbol="far fa-times-circle text-danger"
                                            type="icon"
                                            className="p-0"
                                            click={() => {
                                                resetFile();
                                            }}></UX>
                                    </UX>
                                    <UX mode="warning" type="badge">
                                        {
```
AFTER (ADA compliant):
```jsx
                        <UX type="row">
                            <UX type="column">
                                <UX type="section" sectionType="span">
                                    <UX mode="default" type="badge" className="file-upload-badge">
                                        {AppContext.model.getValue('uploadDocument.fileUpload')[0].name}
                                        <UX
                                            id="removeFileIcon"
                                            symbol="far fa-times-circle text-danger"
                                            type="icon"
                                            className="p-0"
                                            tabIndex="0"
                                            click={() => {
                                                resetFile();
                                            }}></UX>
                                    </UX>
                                    <UX mode="warning" type="badge">
                                        {
```

---

## ADA FIX (badge) from app/src/Pages/ApplicationInfra/EmailRecepients/#index.root.jsx
BEFORE:
```jsx
                        <UX type="badge" className="file-upload-badge">
                            {AppContext.model.getValue('fileUpload[0].name')}
                            <UX
                                symbol="far fa-times-circle text-danger"
                                type="icon"
                                className="p-0"
                                aria-label={Util.getLabelValue('deselect')}
                                click={() => {
                                    resetFile();
                                }}></UX>
                        </UX>
                        <UX mode="warning" type="badge">
                            {rawFileSizeToKB(
```
AFTER (ADA compliant):
```jsx
                        <UX type="badge" className="file-upload-badge">
                            {AppContext.model.getValue('fileUpload[0].name')}
                            <UX
                                symbol="far fa-times-circle text-danger"
                                type="icon"
                                className="p-0"
                                click={() => {
                                    resetFile();
                                }}></UX>
                        </UX>
                        <UX mode="warning" type="badge">
                            {rawFileSizeToKB(
```

---

## ADA FIX (badge) from app/src/Pages/ViewAndMaintain/TRA/AddTAAPetition-Non-ColoradoEmployerInformation/#index.root.jsx
BEFORE:
```jsx
                            <UX type="badge" className="file-upload-badge">
                                {AppContext.model.getValue('fileUpload[0].name')}
                                <UX
                                    symbol="far fa-times-circle text-danger"
                                    type="icon"
                                    className="p-0"
                                    click={() => {
                                        resetFile();
                                    }}></UX>
                            </UX>
                            <UX mode="warning" type="badge">
                                {rawFileSizeToKB(
```
AFTER (ADA compliant):
```jsx
                            <UX type="badge" className="file-upload-badge">
                                {AppContext.model.getValue('fileUpload[0].name')}
                                <UX
                                    symbol="far fa-times-circle text-danger"
                                    type="icon"
                                    className="p-0"
                                    ariaLabel={AppContext.model.getValue('fileUpload[0].name') + ' ' + rawFileSizeToKB(AppContext.model.getValue('fileUpload[0].size.raw'),) + ' ' + ' Remove file'}
                                    click={() => {
                                        resetFile();
                                    }}></UX>
                            </UX>
                            <UX mode="warning" type="badge">
                                {rawFileSizeToKB(
```