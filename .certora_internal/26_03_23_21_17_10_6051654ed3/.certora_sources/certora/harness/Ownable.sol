// SPDX-License-Identifier: MIT

pragma solidity ^0.8.20;

import {Ownable} from "src/Ownable.sol";

contract FirstHarness is Ownable{
    constructor() Ownable(msg.sender){}

    function triedCall() public onlyOwner{}
}