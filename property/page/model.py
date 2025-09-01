# -*- coding: utf-8 -*-
# @Time : 2024/6/23 14:18
# @Author : ruanyf1
from dataclasses import dataclass, field
from typing import List, Optional, Any

from dataclasses import dataclass, field
from typing import List, Optional


# 房源model

@dataclass
class PropertyProfit:
    name: str
    code: str
    status: int
    placeholder: bool
    empName: Optional[str]


@dataclass
class LabelDetail:
    status: bool
    label: str


@dataclass
class Label:
    name: str
    label: str
    done: bool
    list: List[LabelDetail]


@dataclass
class TodoTask:
    taskEnum: str
    taskName: str


@dataclass
class WarningVo:
    warningType: int
    warningDesc: str


@dataclass
class Property:
    propertyEffectiveId: int
    propertyEffectiveNo: str
    estateNo: str
    estateName: str
    estateAddress: str
    cityId: Optional[int]
    cityName: str
    areaId: int
    areaName: str
    plateId: int
    plateName: str
    roomSquare: float
    propertyStatusCode: int
    propertyStatus: str
    sourceId: int
    propertyLevel: Optional[str]
    sourceName: str
    businessId: int
    upShelfStartTime: str
    upShelfEndTime: Optional[str]
    upShelfDay: int
    expectInvalidDay: Optional[str]
    upEndDay: Optional[str]
    tradeType: int
    leaseType: int
    verifyTruth: bool
    verification: bool
    publish: bool
    commonEntrust: bool
    vipEntrust: bool
    elevatorHouse: bool
    suspendStatus: bool
    vrHouse: bool
    keyHouse: bool
    protectedDay: str
    protectedDate: str
    protectedDateTime: str
    tradeProtective: Optional[str]
    autoDownShelfTime: Optional[str]
    maintenanceIntegrity: float
    propertyScore: float
    takeLookNum: int
    rentPrice: float
    listPrice: float
    unitPrice: float
    directionName: str
    roomNo: str
    roomNum: int
    hallNum: int
    toiletNum: int
    layerHighLowName: str
    totalLayer: int
    houseFullYearCode: Optional[str]
    houseFullYear: Optional[str]
    propertyRightSourceCode: Optional[str]
    propertyRightSource: Optional[str]
    coverPicture: Optional[str]
    houseTypeUrl: Optional[str]
    empNo: str
    empName: str
    empAccount: str
    groupId: str
    groupName: str
    shopId: str
    shopName: str
    circleId: str
    circleName: str
    deptId: str
    deptName: str
    lastFollowDescribe: Optional[str]
    lastFollowTime: Optional[str]
    lastHolderFollowDate: Optional[str]
    singleRoomList: Optional[str]
    wholeLeaseNo: Optional[str]
    todoTaskList: List[TodoTask]
    strategyDeptList: Optional[List[str]]
    propertyProfit: List[PropertyProfit]
    tradeStatus: Optional[str]
    isCollected: bool
    houseNotFiveYear: bool
    houseFiveYear: bool
    houseFiveUnionYear: bool
    nearSubway: bool
    nearSchool: bool
    timeCheckHouse: bool
    superGoodHouse: bool
    fullyFurnished: bool
    videoHouse: bool
    ajkPublish: bool
    decorateCode: Optional[str]
    decorateName: Optional[str]
    avgPrice: float
    labelList: List[Label]
    isSee: Optional[str]
    customerLastTakeLookTime: Optional[str]
    longitudeBd: float
    latitudeBd: float
    estateCover: Optional[str]
    publishPrice: Optional[float]
    createYear: Optional[str]
    estateCoverOrigin: Optional[str]
    coverPictureOrigin: Optional[str]
    roomStrategy: Optional[str]
    roomStrategyReturnDate: str
    roomReturnDays: int
    publicPoolType: int
    convertPublicType: Optional[str]
    convertPublicDate: Optional[str]
    warningVo: WarningVo
    vipEntrustAudit: bool
    actualSale: Optional[float]


@dataclass
class Data:
    total: int
    size: int
    current: int
    optimizeCountSql: bool
    searchCount: bool
    countId: Optional[str]
    maxLimit: Optional[str]
    empty: bool
    records: List[Property]


@dataclass
class MainStructure:
    success: bool
    code: int
    msg: str
    data: Data
    fail: bool
