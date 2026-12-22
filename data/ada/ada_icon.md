# ADA examples for Lift <UX type="icon">

---

## ADA FIX (icon) from app/src/Pages/Bam/GenerateSample/#Index.root.jsx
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

## ADA FIX (icon) from app/src/Pages/ViewAndMaintain/TRA/AddTAAPetition-Non-ColoradoEmployerInformation/#index.root.jsx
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

## ADA FIX (icon) from app/src/Pages/Advocacy/AdvocacyInvoiceClosed/Index.jsx
BEFORE:
```jsx
        return (
            <UX
                id={`service_delete_${row.$id}`}
                symbol="far fa-trash-alt"
                className="icon-primary disable-icon"
                type="icon"
                role="button"
                tabIndex="0"
                ariaDisabled="true"
                aria-disabled="true"
                ariaLabel={`Delete disabled row ${getTableRowNumber(index, row)} column 7`}
                ariaLabelText={`Delete disabled row ${getTableRowNumber(index, row)} column 7`}
                arialabel={`Delete disabled row ${getTableRowNumber(index, row)} column 7`}
                labelKey="trash"></UX>
        );
    };

    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="SERVICE_TYPES,YESNO,INVOICE_ACTION,COUNTRY,STATE_PRVNC,INVOICE_FEES">
```
AFTER (ADA compliant):
```jsx
        return (
            <UX
                id={`service_delete_${row.$id}`}
                symbol="far fa-trash-alt"
                className="icon-primary disable-icon"
                type="icon"
                aria-disabled="true"
                ariaLabel={`Delete disabled row ${getTableRowNumber(index, row)} column 7`}
                labelKey="trash"></UX>
        );
    };

    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="SERVICE_TYPES,YESNO,INVOICE_ACTION,COUNTRY,STATE_PRVNC,INVOICE_FEES">
```

---

## ADA FIX (icon) from app/src/Pages/RTAA/EstablishClaim/#index.root.jsx
BEFORE:
```jsx
                showIf={Util.getSessionData('isRtaa') === 'false'}
                steps={AppContext.model.getValue('rtaaSteps')}
                tabid={AppContext.model.getValue('tabId')}></Wizard>
            <UX type="card">
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column" md="10">
                    <p   id="opensmodal" className="sr-only" aria-hidden="true">{appConstants.opensamodal}</p>
                        <UX type="row" showIf={AppContext.model.getValue('grantPermsnUSCIS')}>
                            <UX
                                type="icon"
                                symbol="fa fa-exclamation-triangle triangle-error"
                                className="pl-13"></UX>
                            <UX type="para" labelKey="AuthUIA" className="textDanger mt-1">
```
AFTER (ADA compliant):
```jsx
                showIf={Util.getSessionData('isRtaa') === 'false'}
                steps={AppContext.model.getValue('rtaaSteps')}
                tabid={AppContext.model.getValue('tabId')}></Wizard>
            <UX type="card">
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column" md="10">
                    <span id="opensmodal" hidden>{appConstants.opensamodal}</span>
                        <UX type="row" showIf={AppContext.model.getValue('grantPermsnUSCIS')}>
                            <UX
                                type="icon"
                                symbol="fa fa-exclamation-triangle triangle-error"
                                className="pl-13"></UX>
                            <UX type="para" labelKey="AuthUIA" className="textDanger mt-1">
```

---

## ADA FIX (icon) from app/src/Pages/Appeal/AppealCaseFolder/#index.root.jsx
BEFORE:
```jsx
            row.docSrcCD !== 'SYST' && AppContext.model.getValue('staffDeleteAppealCaseFoldeRole') === true
        ) {
            return (
                <UX
                    id={`edit_${row.aplDocID}`}
                    symbol="far fa-trash-alt"
                    className="icon-primary trashcolor"
                    arialabel={`${Util.getLabelValue('delete')} ${row.docTitleNA || ''}`}
                    ariaLabel={`${Util.getLabelValue('delete')} ${row.docTitleNA || ''}`}
                    useAriaTag="true"
                    tabIndex="0"
                    click={() => {
                        Navigate.to('/Appeal/DeleteAppealCaseDocument', {
                            model: {
                                aplDocId: row.aplDocID,
                                appealId: AppContext.model.getValue('appealId'),
                                issueBasicDetials: AppContext.model.getValue('issueBasicDetials'),
                            },
                        });
                    }}
                    type="button"></UX>
            );
        } else {
            return (
                <UX
                    id={`edit_${row.$id}`}
                    symbol="far fa-trash-alt"
```
AFTER (ADA compliant):
```jsx
            row.docSrcCD !== 'SYST' && AppContext.model.getValue('staffDeleteAppealCaseFoldeRole') === true
        ) {
            return (
                <UX
                    id={`edit_${row.aplDocID}`}
                    symbol="far fa-trash-alt"
                    className="dtmb-icon-primary trashcolor"
                    type="icon"
                    arialabel={`${Util.getLabelValue('delete')} ${row.docTitleNA || ''}`}
                    ariaLabel={`${Util.getLabelValue('delete')} ${row.docTitleNA || ''}`}
                    click={() => {
                        Navigate.to('/Appeal/DeleteAppealCaseDocument', {
                            model: {
                                aplDocId: row.aplDocID,
                                appealId: AppContext.model.getValue('appealId'),
                                issueBasicDetials: AppContext.model.getValue('issueBasicDetials'),
                            },
                        });
                    }}
                ></UX>
            );
        } else {
            return (
                <UX
                    id={`edit_${row.$id}`}
                    symbol="far fa-trash-alt"
```

---

## ADA FIX (icon) from app/src/Pages/Advocacy/AdvocacyInvoice/Index.jsx
BEFORE:
```jsx
    };

    const NotesEdit = (index, row) => (
        <UX
            id={`edit_${row.$id}`}
            symbol="editIcon"
            className="icon-primary cursor-pointer"
            type="icon"
            tabIndex="0"
            hyperlink="true"
            ariaLabel={Util.getLabelValue('EditNoteAria') + ' ' + row.createUser}
            role="button"
            click={() => {
                showUpdateNotes(row);
            }}></UX>
    );

    const deleteNote = async (notes) => {
```
AFTER (ADA compliant):
```jsx
    };

    const NotesEdit = (index, row) => (
        <UX
            id={`edit_${row.$id}`}
            symbol="editIcon"
            className="icon-primary cursor-pointer editbutton ml-3"
            type="button"
            tabIndex="0"
            hyperlink="true"
            arialabel={Util.getLabelValue('EditNoteAria') + ' ' + row.createUser}
            click={() => {
                showUpdateNotes(row);
            }}></UX>
    );

    const deleteNote = async (notes) => {
```

---

## ADA FIX (icon) from app/src/Pages/Advocacy/AdvocacyInvoiceClosed/Index.jsx
BEFORE:
```jsx
        );
    };

    const Delete = (index, row) => {
        return (
            <UX
                showIf={row.$id > 0}
                symbol="far fa-trash-alt"
                class="icon-primary cursor-pointer"
                type="icon"
                labelKey="trash"></UX>
        );
    };

    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="SERVICE_TYPES,YESNO,INVOICE_ACTION,COUNTRY,STATE_PRVNC,INVOICE_FEES">
```
AFTER (ADA compliant):
```jsx
        );
    };

    const Delete = (index, row) => {
        return (
            <UX
                id={`service_delete_${row.$id}`}
                symbol="far fa-trash-alt"
                className="icon-primary disable-icon"
                type="icon"
                role="button"
                tabIndex="0"
                ariaDisabled="true"
                aria-disabled="true"
                ariaLabel={`Delete disabled row ${getTableRowNumber(index, row)} column 7`}
                ariaLabelText={`Delete disabled row ${getTableRowNumber(index, row)} column 7`}
                arialabel={`Delete disabled row ${getTableRowNumber(index, row)} column 7`}
                labelKey="trash"></UX>
        );
    };

    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="SERVICE_TYPES,YESNO,INVOICE_ACTION,COUNTRY,STATE_PRVNC,INVOICE_FEES">
```

---

## ADA FIX (icon) from app/src/Pages/Advocacy/AdvocacyInvoiceClosed/Index.jsx
BEFORE:
```jsx
        for (let i = 0; i < len; i++) {
            bytes[i] = binary_string.charCodeAt(i);
        }

        return bytes;
    }
    const NotesEdit = (index, row) => (
        <UX
            id={`edit_${row.$id}`}
            symbol="editIcon"
            className="icon-primary disable-icon"
            type="icon"
            disabled></UX>
    );

    const NotesDelete = (index, row) => {
        return (
            <UX
                id={`delete_${row.$id}`}
                symbol="far fa-trash-alt"
                className="icon-primary disable-icon"
                type="icon"
                disabled></UX>
        );
    };

    const Action = (index, row) => {
```
AFTER (ADA compliant):
```jsx
        for (let i = 0; i < len; i++) {
            bytes[i] = binary_string.charCodeAt(i);
        }

        return bytes;
    }

    const getPaperInvoiceNumber = () => {
        const invoiceNumber = AppContext.model.getValue('advocateDetailsViewModel.invoiceNu');
        return invoiceNumber !== null && invoiceNumber !== undefined
            ? invoiceNumber
            : Util.getLabelValue('notavailble');
    };

    const getNotesRowNumber = (index, row) => (index !== undefined && index !== null ? index + 1 : row.$id + 1);

    const NotesEdit = (index, row) => (
        <UX
            id={`edit_${row.$id}`}
            symbol="editIcon"
            className="icon-primary disable-icon"
            ariaLabelText={`Edit disabled row ${getNotesRowNumber(index, row)} column 4`}
            arialabel={`Edit disabled row ${getNotesRowNumber(index, row)} column 4`}
            ariaDisabled="true"
            type="icon"
            disabled></UX>
    );

    const NotesDelete = (index, row) => {
        return (
            <UX
                id={`delete_${row.$id}`}
                symbol="far fa-trash-alt"
                className="icon-primary disable-icon"
                ariaLabelText={`Delete disabled row ${getNotesRowNumber(index, row)} column 5`}
                arialabel={`Delete disabled row ${getNotesRowNumber(index, row)} column 5`}
                ariaDisabled="true"
                type="icon"
                disabled></UX>
        );
    };

    const Action = (index, row) => {
```

---

## ADA FIX (icon) from app/src/Pages/RTAA/EstablishClaim/#index.root.jsx
BEFORE:
```jsx
                showIf={Util.getSessionData('isRtaa') === 'false'}
                steps={AppContext.model.getValue('rtaaSteps')}
                tabid={AppContext.model.getValue('tabId')}></Wizard>
            <UX type="card">
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column" md="10">
                    <UX type="para" id="opensmodal" className="sr-only">{appConstants.opensamodal}</UX>
                        <UX type="row" showIf={AppContext.model.getValue('grantPermsnUSCIS')}>
                            <UX
                                type="icon"
                                symbol="fa fa-exclamation-triangle triangle-error"
                                className="pl-13"></UX>
                            <UX type="para" labelKey="AuthUIA" className="textDanger mt-1">
```
AFTER (ADA compliant):
```jsx
                showIf={Util.getSessionData('isRtaa') === 'false'}
                steps={AppContext.model.getValue('rtaaSteps')}
                tabid={AppContext.model.getValue('tabId')}></Wizard>
            <UX type="card">
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column" md="10">
                    <p   id="opensmodal" className="sr-only" aria-hidden="true">{appConstants.opensamodal}</p>
                        <UX type="row" showIf={AppContext.model.getValue('grantPermsnUSCIS')}>
                            <UX
                                type="icon"
                                symbol="fa fa-exclamation-triangle triangle-error"
                                className="pl-13"></UX>
                            <UX type="para" labelKey="AuthUIA" className="textDanger mt-1">
```

---

## ADA FIX (icon) from app/src/Pages/Bam/QCAuditLog/Index.jsx
BEFORE:
```jsx
                        (!row.recordCreated && row.createdUser !== AppContext.model.getValue('loggedInuserId') && !AppContext.model.getValue('isSupervisor')) ? true : false
                }
                click={() => {
                    editRecord(row);
                }}>
                <UX
                    id={`edit_${row.$id} `}
                    symbol="editIcon"
                    className="icon-primary cursor-pointer"
                    hyperlink="true"
                    type="icon">
                </UX>
            </UX >
        );
    };

    const editRecord = async (row) => {
        const loggedInuserId = AppContext.model.getValue('loggedInuserId');
        let isSup = AppContext.model.getValue('isSupervisor');
```
AFTER (ADA compliant):
```jsx
                        (!row.recordCreated && row.createdUser !== AppContext.model.getValue('loggedInuserId') && !AppContext.model.getValue('isSupervisor')) ? true : false
                }
                click={() => {
                    editRecord(row);
                }}>
                <UX
                    id={`editIcon_${row.$id}`}
                    symbol="editIcon"
                    className="icon-primary cursor-pointer"
                    type="icon"
                    ariaHidden="true"
                    tabIndex="-1">
                </UX>
            </UX>
        );
    };

    const editRecord = async (row) => {
        const loggedInuserId = AppContext.model.getValue('loggedInuserId');
        let isSup = AppContext.model.getValue('isSupervisor');
```

---

## ADA FIX (icon) from app/src/Pages/RTAA/DataPrivacy/Index.jsx
BEFORE:
```jsx
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            ariaLabel={closeButtonAriaLabel}
                                            aria-label={closeButtonAriaLabel}
                                            click={() => closeDataPrivacyModal()}
                                        >
                                            <span className="sr-only">{closeButtonAriaLabel}</span>
                                            <UX type="icon" className="fa fa-times" aria-hidden="true"></UX>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
                                        <UX type="column">
                                            <UX type="para" id="dataPrivacyDialogDesc1" labelKey="dataprivauthtextone"></UX>
```
AFTER (ADA compliant):
```jsx
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            ariaLabel={closeButtonAriaLabel}
                                            arialabel={closeButtonAriaLabel}
                                            aria-label={closeButtonAriaLabel}
                                            click={() => closeDataPrivacyModal()}
                                        >
                                            <span className="sr-only">{closeButtonAriaLabel}</span>
                                            <span className="fa fa-times" aria-hidden="true"></span>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
                                        <UX type="column">
                                            <UX type="para" id="dataPrivacyDialogDesc1" labelKey="dataprivauthtextone"></UX>
```

---

## ADA FIX (icon) from app/src/Pages/RTAA/DataPrivacy/Index.jsx
BEFORE:
```jsx
                                        </UX>
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            click={() => closeDataPrivacyModal()}
                                          >
                                            <span className="sr-only">{Util.getLabelValue('closebtn')}</span>
                                            <UX type="icon" className="fa fa-times"></UX>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
                                        <UX type="column">
                                            <UX type="para" id="dataPrivacyDialogDesc1" labelKey="dataprivauthtextone"></UX>
```
AFTER (ADA compliant):
```jsx
                                        </UX>
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            ariaLabel={closeButtonAriaLabel}
                                            aria-label={closeButtonAriaLabel}
                                            click={() => closeDataPrivacyModal()}
                                        >
                                            <span className="sr-only">{closeButtonAriaLabel}</span>
                                            <UX type="icon" className="fa fa-times" aria-hidden="true"></UX>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
                                        <UX type="column">
                                            <UX type="para" id="dataPrivacyDialogDesc1" labelKey="dataprivauthtextone"></UX>
```

---

## ADA FIX (icon) from app/src/Pages/Bam/GenerateSample/#Index.root.jsx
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

## ADA FIX (icon) from app/src/Pages/FFUploadDocument/FFUploadDocumentBody.jsx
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

## ADA FIX (icon) from app/src/Pages/RTAA/DataPrivacy/Index.jsx
BEFORE:
```jsx
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            click={() => closeDataPrivacyModal()}
                                            aria-label={Util.getLabelValue('closebtn')}
                                            ariaLabelText={Util.getLabelValue('closebtn')}
                                            title={Util.getLabelValue('closebtn')}>
                                            <span className="sr-only">{Util.getLabelValue('closebtn')}</span>
                                            <UX type="icon" className="fa fa-times"></UX>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
```
AFTER (ADA compliant):
```jsx
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            click={() => closeDataPrivacyModal()}
                                          >
                                            <span className="sr-only">{Util.getLabelValue('closebtn')}</span>
                                            <UX type="icon" className="fa fa-times"></UX>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
```

---

## ADA FIX (icon) from app/src/Pages/RTAA/DataPrivacy/Index.jsx
BEFORE:
```jsx
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            click={() => closeDataPrivacyModal()}
                                            aria-label={Util.getLabelValue('close')}
                                            ariaLabelText={Util.getLabelValue('close')}
                                            title={Util.getLabelValue('close')}>
                                            <UX type="icon" className="fa fa-times"></UX>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
                                        <UX type="column">
```
AFTER (ADA compliant):
```jsx
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            click={() => closeDataPrivacyModal()}
                                            aria-label={Util.getLabelValue('closebtn')}
                                            ariaLabelText={Util.getLabelValue('closebtn')}
                                            title={Util.getLabelValue('closebtn')}>
                                            <span className="sr-only">{Util.getLabelValue('closebtn')}</span>
                                            <UX type="icon" className="fa fa-times"></UX>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
                                        <UX type="column">
```

---

## ADA FIX (icon) from app/src/Pages/RTAA/DataPrivacy/Index.jsx
BEFORE:
```jsx
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            click={() => closeDataPrivacyModal()}
                                            aria-label="Close button"
                                            ariaLabelText="Close button"
                                            title="Close button">
                                            <UX type="icon" className="fa fa-times"></UX>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
                                        <UX type="column">
```
AFTER (ADA compliant):
```jsx
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            click={() => closeDataPrivacyModal()}
                                            aria-label={Util.getLabelValue('close')}
                                            ariaLabelText={Util.getLabelValue('close')}
                                            title={Util.getLabelValue('close')}>
                                            <UX type="icon" className="fa fa-times"></UX>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
                                        <UX type="column">
```

---

## ADA FIX (icon) from app/src/Pages/ApplicationInfra/EmailRecepients/#index.root.jsx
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

## ADA FIX (icon) from app/src/Pages/ViewAndMaintain/TRA/AddTAAPetition-Non-ColoradoEmployerInformation/#index.root.jsx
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

---

## ADA FIX (icon) from app/src/Pages/Benefits/ClaimantHome/#Index.root.jsx
BEFORE:
```jsx
                                ' col-12 col-sm-6 col-md-3 mb-3  center-box'
                            }>
                            <UX type="row" className="center-box">
                                <UX
                                    linkWith="selfEmployedIn"
                                    position="top"
                                    ariaLabel={Util.getLabelValue('registerForWorkLbl') + ' tooltip ' + Util.getLabelValue('tooltiptwo')}
                                    type="tooltip"
                                    tooltipIcon="fas fa-question"
                                    id="tooltip-icon-claimanthome-self"
                                    labelKey="tooltiptwo"></UX>
                                <UX
                                id="addressbook"
                                    className="fa fa-address-book claimantbox-color pl-0"
                                    type="icon"></UX>
                                <UX
```
AFTER (ADA compliant):
```jsx
                                ' col-12 col-sm-6 col-md-3 mb-3  center-box'
                            }>
                            <UX type="row" className="center-box">
                                <UX
                                    linkWith="selfEmployedIn"
                                    position="top"
                                    ariaLabel={Util.getLabelValue('registerForWorkLbl') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('tooltiptwo')}
                                    type="tooltip"
                                    tooltipIcon="fas fa-question"
                                    id="tooltip-icon-claimanthome-selfemp"
                                    labelKey="tooltiptwo"></UX>
                                <UX
                                id="addressbook"
                                    className="fa fa-address-book claimantbox-color pl-0"
                                    type="icon"></UX>
                                <UX
```

---

## ADA FIX (icon) from app/src/Pages/Benefits/NonMonetary/Advocacy/AdvocacyInvoice/Index.jsx
BEFORE:
```jsx
    const NotesEdit = (index, row) => (
        <UX
            id={`edit_${row.$id}`}
            symbol="editIcon"
            className="icon-primary cursor-pointer"
            type="icon"
            hyperlink="true"
            ariaLabel={Util.getLabelValue('EditNoteAria') + ' ' + row.createUser}
            role="button"
            click={() => {
                showUpdateNotes(row);
            }}></UX>
```
AFTER (ADA compliant):
```jsx
    const NotesEdit = (index, row) => (
        <UX
            id={`edit_${row.$id}`}
            symbol="editIcon"
            className="icon-primary cursor-pointer"
            type="icon"
            tabIndex="0"
            hyperlink="true"
            ariaLabel={Util.getLabelValue('EditNoteAria') + ' ' + row.createUser}
            role="button"
            click={() => {
                showUpdateNotes(row);
            }}></UX>
```

---

## ADA FIX (icon) from app/src/Pages/Benefits/NonMonetary/Advocacy/AdvocacyInvoice/Index.jsx
BEFORE:
```jsx
        <UX
            id={`edit_${row.$id}`}
            symbol="editIcon"
            className="icon-primary cursor-pointer"
            type="icon"
            hyperlink="true"
            role="button"
            click={() => {
                showUpdateNotes(row);
            }}></UX>
    );

```
AFTER (ADA compliant):
```jsx
        <UX
            id={`edit_${row.$id}`}
            symbol="editIcon"
            className="icon-primary cursor-pointer"
            type="icon"
            hyperlink="true"
            ariaLabel={Util.getLabelValue('EditNoteAria') + ' ' + row.createUser}
            role="button"
            click={() => {
                showUpdateNotes(row);
            }}></UX>
    );

```

---

## ADA FIX (icon) from app/src/Pages/Benefits/NonMonetary/Advocacy/AdvocacyInvoice/Index.jsx
BEFORE:
```jsx
        return (
            <UX
                id={`delete_${row.$id}`}
                symbol="far fa-trash-alt"
                className="icon-primary cursor-pointer"
                type="icon"
                click={() => {
                    deleteNote(row);
                }}></UX>
        );
    };

    const Service = (index, row) => {
        return (
            <UX
                ref-table="SERVICE_TYPES"
                defaultOption="true"
                ariaLabelText = {Util.getLabelValue('service')}
                model={`serviceDetailsSearch[${row.$id}].serviceType`}
                type="select"></UX>
        );
    };

    const Datee = (index, row) => {
        return (
            <UX
                type="date"
                maskedLabelKey = {Util.getLabelValue('datee')}
                model={`serviceDetailsSearch[${row.$id}].seriveDate`}></UX>
        );
    };
    const Delete = (index, row) => {
        return (
            <UX type="section">
```
AFTER (ADA compliant):
```jsx
        return (
            <UX
                id={`delete_${row.$id}`}
                symbol="far fa-trash-alt"
                className="icon-primary cursor-pointer"
                type="icon"
                tabIndex="0"
                ariaLabel={Util.getLabelValue('DeleteNoteAria') + ' ' + row.createUser}
                click={() => {
                    deleteNote(row);
                }}></UX>
        );
    };

    const Service = (index, row) => {
        return (
            <UX
                id={`serviceDetailsSearchService${row.$id}`}
                ref-table="SERVICE_TYPES"
                defaultOption="true"
                labelKey="service"
                className="hideCustomLabel"
                model={`serviceDetailsSearch[${row.$id}].serviceType`}
                type="select"></UX>
        );
    };

    const Datee = (index, row) => {
        return (
            <UX
                id={`serviceDetailsSearchDate${row.$id}`}
                type="date"
                labelKey="datee"
                className="hideCustomLabel"
                model={`serviceDetailsSearch[${row.$id}].seriveDate`}></UX>
        );
    };
    const Delete = (index, row) => {
        return (
            <UX type="section">
```

---

## ADA FIX (icon) from app/src/Pages/Benefits/NonMonetary/Advocacy/AdvocacyInvoice/Index.jsx
BEFORE:
```jsx
        <UX
            id={`edit_${row.$id}`}
            symbol="editIcon"
            className="icon-primary cursor-pointer"
            type="icon"
            hyperlink="true"
            click={() => {
                showUpdateNotes(row);
            }}></UX>
    );

    const deleteNote = async (notes) => {
```
AFTER (ADA compliant):
```jsx
        <UX
            id={`edit_${row.$id}`}
            symbol="editIcon"
            className="icon-primary cursor-pointer"
            type="icon"
            hyperlink="true"
            role="button"
            click={() => {
                showUpdateNotes(row);
            }}></UX>
    );

    const deleteNote = async (notes) => {
```

---

## ADA FIX (icon) from app/src/Pages/Benefits/NonMonetary/Appeal/AppealCaseFolder/#index.root.jsx
BEFORE:
```jsx
        }
    };
    const DeleteFooter = (row) => {
        return (
            <UX
                symbol="far fa-trash-alt"
                className="icon-primary trashcolor"
                type="icon"
                click={resetNewRow}
                showIf={
                    AppContext.model.getValue('uploadDocumentFile.fileUpload') !== undefined
                }></UX>
        );
    };
```
AFTER (ADA compliant):
```jsx
        }
    };
    const DeleteFooter = (row) => {
        return (
            <UX
                symbol="far fa-trash-alt"
                className="dtmb-icon-primary trashcolor"
                type="icon"
                tabIndex="0"
                click={resetNewRow}
                showIf={
                    AppContext.model.getValue('uploadDocumentFile.fileUpload') !== undefined
                }></UX>
        );
    };
```

---

## ADA FIX (icon) from app/src/Pages/Benefits/Claims/ViewAndMaintain/ContactInformation/Summary/#index.root.jsx
BEFORE:
```jsx
                                            <UX
                                                type="hyperLink"
                                                ariaDescribedby="opensamodalid"
                                                click={() => {
                                                    editMailHold();
                                                }}
                                                ariaLabel={Util.getLabelValue('editMailHold')}
                                                labelKey="editlbl"></UX>
                                            <UX
                                                symbol="editIcon"
                                                class="icon-primary cursor-pointer"
                                                type="icon"
```
AFTER (ADA compliant):
```jsx
                                            <UX
                                                type="hyperLink"
                                                ariaDescribedby="opensamodalid"
                                                click={() => {
                                                    editMailHold();
                                                }}
                                                role="button"
                                                className="text-decoration-none"
                                                ariaLabel={Util.getLabelValue('editMailHold')}
                                                labelKey="editlbl"></UX>
                                            <UX
                                                symbol="editIcon"
                                                class="icon-primary cursor-pointer"
                                                type="icon"
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\UXModule\DownloadFile\DownloadFile.jsx
```jsx
<UX
                type="icon"
                className={props.className}
                symbol={props.symbol}
                ariaLabel={props.ariaLabel}
                tabIndex={props.tabIndex}
                ariaDescribedby={props.ariaDescribedby}
                mode="primary"
                click={() => downloadFileClick()}>
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\Pages\FFUploadDocument\FFUploadDocumentBody.jsx
```jsx
<UX
                                            id="removeFileIcon"
                                            symbol="far fa-times-circle text-danger"
                                            type="icon"
                                            className="p-0"
                                            tabIndex="0"
                                            click={() => {
                                                resetFile();
                                            }}>
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\Pages\ViewAndMaintain\TRA\AddTAAPetition-Non-ColoradoEmployerInformation\#index.root.jsx
```jsx
<UX
                                    symbol="far fa-times-circle text-danger"
                                    type="icon"
                                    className="p-0"
                                    ariaLabel={AppContext.model.getValue('fileUpload[0].name') + ' ' + rawFileSizeToKB(AppContext.model.getValue('fileUpload[0].size.raw'),) + '  Remove file'}
                                    click={() => {
                                        resetFile();
                                    }}>
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\Pages\ViewAndMaintain\TRA\AddTAAPetitionEmployerInfo\#index.root.jsx
```jsx
<UX
                                            symbol="far fa-times-circle text-danger"
                                            type="icon"
                                            className="p-0"
                                            ariaLabel={AppContext.model.getValue('fileUpload[0].name') + ' ' + rawFileSizeToKB(AppContext.model.getValue('fileUpload[0].size.raw')) + ' Remove file'}
                                            click={() => {
                                                resetFile();
                                            }}>
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\Pages\RTAA\EstablishClaim\#index.root.jsx
```jsx
<UX
                                            type="icon"
                                            className="fas fa-sm fa-circle status-success"
                                            ariaLabel="complete-symbol"
                                            ariaHidden={true}
                                        />
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\Pages\Revenue\WOTC\IndividualApplication\ApplicationWizard\#Index.root.jsx
```jsx
<UX
                symbol="far fa-trash-alt"
                type="icon"
                tabIndex="0"
                showIf={CheckUserPrmsorBtnLbl('savedata')}
                className="p-0"
                click={() => {
                    showDeleteDialog(row);
                }}>
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\Pages\Revenue\FieldAudit\ConductFieldAudit\ConductAudit\VerificationOfPayroll\VerificationOfPayroll.jsx
```jsx
<UX
                    id={`edit_${row.$id}`}
                    symbol="fas fa-pen"
                    class="icon-primary"
                    type="icon"
                    tabIndex="0"
                    click={() => {
                        this.modifyFieldAudit(row);
                    }}>
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\Pages\Revenue\FieldAudit\ConductFieldAudit\ConductAudit\VerificationOfPayroll\VerificationOfPayroll.jsx
```jsx
<UX
                    id={`edit_${row.$id}`}
                    symbol="fas fa-trash-alt"
                    className="icon-primary disable-icon"
                    type="icon"
                    tabIndex="0">
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\Pages\Revenue\FieldAudit\ConductFieldAudit\ConductAudit\VerificationOfPayroll\VerificationOfPayroll.jsx
```jsx
<UX
                    id={`edit_${row.$id}`}
                    symbol="fas fa-trash-alt"
                    class="icon-primary"
                    type="icon"
                    tabIndex="0"
                    click={() => {
                        this.deleteFieldAudit(row);
                    }}>
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\Pages\PUA\PUAWageInformation\#Index.root.jsx
```jsx
<UX
                                            className="p-0 m-0 far fa-times-circle text-danger"
                                            type="icon"
                                            id="resetbutton"
                                            ariaLabel={Util.getLabelValue('removefile') + ' ' + AppContext.model.getValue('uploadDocument.fileUpload[0].name') + ' ' + rawFileSizeToKB(AppContext.model.getValue('uploadDocument.fileUpload[0].size.raw'))}
                                            click={() => {
                                                ResetFile();
                                            }}
                                        >
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\Pages\Common\GeneralLedger\ExternalAccountingTransactions\GLUpload\#Index.root.jsx
```jsx
<UX
                                    labelKey="Action"
                                    id="Uploaded"
                                    className="col-md-2 bold"
                                    type="icon"
                                    useAriaTag="0"
                                    ariaLabel="Delete Attached Document">
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\Pages\Common\GeneralLedger\ExternalAccountingTransactions\SupportingDocumentation\#Index.root.jsx
```jsx
<UX
                                id="Uploaded"
                                labelKey="Action"
                                className="col-md-2 bold"
                                type="icon"
                                useAriaTag="0"
                                ariaLabel="Delete Uploaded Documents">
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\Pages\Common\GeneralLedger\ExternalAccountingTransactions\SupportingDocumentation\#Index.root.jsx
```jsx
<UX
                                id="Attached"
                                labelKey="Action"
                                className="col-md-2 bold"
                                type="icon"
                                useAriaTag="0"
                                ariaLabel="Delete Attached Documents">
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\Pages\BAM\GenerateSample\#Index.root.jsx
```jsx
<UX
                                    symbol="far fa-times-circle text-danger"
                                    type="icon"
                                    className="p-0"
                                    ariaLabel={AppContext.model.getValue('uploadDocumentFile.fileUpload[0].name') + ' ' + rawFileSizeToKB(AppContext.model.getValue('uploadDocumentFile.fileUpload[0].size.raw'),) + '  Remove file'}
                                    click={() => {
                                        resetFile(false);
                                    }}>
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\Pages\BAM\QCAuditLog\Index.jsx
```jsx
<UX
                    id={`delete_${row.$id}`}
                    symbol="far fa-trash-alt"
                    className="icon-primary cursor-pointer"
                    type="icon"
                    ariaHidden="true"
                    tabIndex="-1">
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\Pages\BAM\QCAuditLog\Index.jsx
```jsx
<UX
                    id={`editIcon_${row.$id}`}
                    symbol="editIcon"
                    className="icon-primary cursor-pointer"
                    type="icon"
                    ariaHidden="true"
                    tabIndex="-1">
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\Pages\Appeal\AppealCaseFolder\#index.root.jsx
```jsx
<UX
                        id={`edit_${row.$id}`}
                        symbol="far fa-trash-alt"
                        className="icon-primary disable-icon"
                        arialabel={`${Util.getLabelValue('delete')} ${row.docTitleNA || ''} disabled`}
                        ariaLabel={`${Util.getLabelValue('delete')} ${row.docTitleNA || ''} disabled`}
                        aria-disabled="true"
                        type="icon">
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\Pages\Appeal\AppealCaseFolder\#index.root.jsx
```jsx
<UX
                symbol="far fa-trash-alt"
                className="dtmb-icon-primary trashcolor"
                type="icon"
                arialabel={Util.getLabelValue('delete')}
                ariaLabel={Util.getLabelValue('delete')}
                useAriaTag="true"
                tabIndex="0"
                click={resetNewRow}
                showIf={
                    AppContext.model.getValue('uploadDocumentFile.fileUpload') !== undefined
                }>
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\Pages\Advocacy\AdvocacyInvoiceClosed\Index.jsx
```jsx
<UX
                id={`edit_${row.$id}`}
                symbol="editIcon"
                className="icon-primary disable-icon kv-label"
                ariaDisabled="true"
                aria-disabled="true"
                role="button"
                tabIndex="0"
                type="icon"
            >
```

---

## ADA COMPLIANT PATTERN (icon) from app\src\Pages\Advocacy\AdvocacyInvoiceClosed\Index.jsx
```jsx
<UX
                id={`Notesdelete_${row.$id}`}
                symbol="far fa-trash-alt"
                className="icon-primary disable-icon"
                ariaLabel={`Delete disabled row ${rowIndex + 2} column 5`}
                type="icon"
                aria-disabled="true"
                labelKey="trash"
            >
```